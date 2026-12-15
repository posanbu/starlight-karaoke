"""The editable projection contains only fields used by the public player."""

import json
import re
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
SONGS = range(1, 7)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def filename(i):
    return Path(read(ROOT / "config/native" / f"{i:02}.json")["file"]).stem + ".json"


def midi(pitch):
    if pitch is None:
        return None
    if not re.fullmatch(r"[A-G](?:♯{1,2}|♭{1,2})?[0-9]", pitch):
        raise ValueError(f"Unknown pitch spelling {pitch!r}")
    natural = (0, 2, 4, 5, 7, 9, 11)["CDEFGAB".index(pitch[0])]
    return (int(pitch[-1]) + 1) * 12 + natural + pitch.count("♯") - pitch.count("♭")


def degree(tonic, pitch):
    if pitch is None:
        return None, None

    def step(p):
        return int(p[-1]) * 7 + "CDEFGAB".index(p[0])

    octave, idx = divmod(step(pitch) - step(tonic), 7)
    delta = midi(pitch) - midi(tonic) - 12 * octave - (0, 2, 4, 5, 7, 9, 11)[idx]
    return "♭" * (-delta) + "♯" * delta + str(idx + 1), octave


def pitches(bar):
    for part in bar["parts"]:
        yield from part["notes"]
        if "lower" in part:
            yield from part["lower"]["notes"]


def project(song):
    """Strip redundant values. Keep display spaces, written pitches and the audio clock."""
    public = {
        k: song[k]
        for k in (
            "id",
            "roles",
            "colors",
            "duration_ms",
            "barLengths",
            "bars",
            "keys",
            "staffMusic",
            "backing",
            "solos",
            "snare",
            "staffClock",
            "starts",
        )
    }
    public["keys"] = [[k[0], k[1], k[2], k[4]] for k in public["keys"]]
    for bar in public["staffMusic"] + public["backing"]:
        if "notes" in bar and bar.pop("notes") != (bar["parts"][0]["notes"] if bar["parts"] else []):
            raise ValueError(f"Unexpected lead voice in bar {bar['m']}")
        for note in pitches(bar):
            if note.pop(3) != midi(note[2]):
                raise ValueError(f"Inconsistent pitch in bar {bar['m']}")
    public["phrases"] = [{k: p[k] for k in ("id", "staff", "notes")} for p in song["phrases"]]
    public["notes"] = [
        {
            k: n[k]
            for k in (
                "id",
                "staff",
                "bar",
                "tick",
                "duration",
                "tie",
                "pitch",
                "start_ms",
                "end_ms",
                "display",
                "tail",
            )
            if k in n
        }
        for n in song["notes"]
    ]
    return public


def write_source(path, obj):
    # One record per line makes the change to one note or one bar easy to review.
    rows = []
    for k, v in obj.items():
        value = compact(v)
        if isinstance(v, list) and v and isinstance(v[0], (dict, list)):
            value = "[\n    " + ",\n    ".join(map(compact, v)) + "\n  ]"
        rows.append(compact(k) + ": " + value)
    path.write_bytes(("{\n  " + ",\n  ".join(rows) + "\n}\n").encode())


def interval(a, b):
    a, b = sorted((a, b), key=lambda n: n.midi)

    def dia(n):
        return 7 * int(n.pitch[-1]) + "CDEFGAB".index(n.pitch[0])

    steps = abs(dia(b) - dia(a))
    octs, j = divmod(steps, 7)
    semis = b.midi - a.midi
    dev = semis - octs * 12 - [0, 2, 4, 5, 7, 9, 11][j]
    quality = (
        {0: "纯", 1: "增", -1: "减"} if j in (0, 3, 4) else {0: "大", -1: "小", 1: "增", -2: "减"}
    ).get(dev, "")
    degree = steps + 1
    return quality + ("〇一二三四五六七八九十"[degree] if degree <= 10 else str(degree)) + "度"


def harmonies(tracks):
    if len(tracks) < 2:
        return []
    a, b = tracks.values()
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        x, y = a[i], b[j]
        start, end = max(x.start_ms, y.start_ms), min(x.end_ms, y.end_ms)
        if start < end and None not in (x.midi, y.midi):
            out.append(
                dict(
                    start_ms=start,
                    end_ms=end,
                    a=x.id,
                    b=y.id,
                    semitones=abs(y.midi - x.midi),
                    interval=interval(x, y),
                )
            )
        if x.end_ms <= y.end_ms:
            i += 1
        if y.end_ms <= x.end_ms:
            j += 1
    return out


def render(song):
    i = song["id"]
    song["keys"] = [[m, sig, one, midi(one), key] for m, sig, one, key in song["keys"]]
    if song["keys"][0][0] != 1 or any(a[0] >= b[0] for a, b in zip(song["keys"], song["keys"][1:])):
        raise ValueError(f"Song {i} has unordered keys")
    for bar in song["staffMusic"] + song["backing"]:
        for note in pitches(bar):
            note.insert(3, midi(note[2]))
    for bar in song["staffMusic"]:
        bar["notes"] = bar["parts"][0]["notes"] if bar["parts"] else []
    by_id = {}
    tracks = {int(s): [] for s in song["roles"]}
    notes = []
    for n in song["notes"]:
        key = n["id"]
        role = song["roles"][str(n["staff"])]
        track = tracks[n["staff"]]
        if key in by_id or key != f"{i:02}.{n['staff']}.{n['bar']}.{n['tick']}":
            raise ValueError(f"Invalid or duplicate note ID {key}")
        if not 0 <= n["start_ms"] < n["end_ms"] <= song["duration_ms"] or (
            track and track[-1].end_ms > n["start_ms"]
        ):
            raise ValueError(f"Invalid or overlapping vocal timing at {key}")
        if "tail" in n and not n["start_ms"] < n["tail"]["start_ms"] < n["end_ms"]:
            raise ValueError(f"Invalid syllable timing at {key}")
        tonic = next(k[2] for k in reversed(song["keys"]) if n["bar"] >= k[0])
        p = midi(n["pitch"])
        deg, octv = degree(tonic, n["pitch"])
        n.update(
            role=role,
            unit=n["display"].strip(),
            midi=p,
            tonic=tonic,
            degree=deg,
            octave=octv,
            hz=None if p is None else round(440 * 2 ** ((p - 69) / 12), 3),
        )
        track.append(SimpleNamespace(**n))
        by_id[key] = n
        notes.append(n)
    used = set()
    phrases = []
    for line in song["phrases"]:
        seq = [by_id[k] for k in line["notes"]]
        first, last = seq[0], seq[-1]
        if not first["unit"]:
            raise ValueError(f"Missing first syllable in {line['id']}")
        for n in seq:
            if n["staff"] != line["staff"] or n["id"] in used:
                raise ValueError(f"Invalid phrase assignment at {n['id']}")
            used.add(n["id"])
            if n["unit"]:
                head = n
            head["word_end_ms"] = n["end_ms"]
        phrases.append(
            dict(
                id=line["id"],
                staff=line["staff"],
                role=first["role"],
                first_bar=first["bar"],
                last_bar=last["bar"],
                start_ms=first["start_ms"],
                end_ms=last["end_ms"],
                text="".join(n["display"] for n in seq),
                notes=line["notes"],
            )
        )
    if used != set(by_id):
        raise ValueError(f"Unassigned notes in song {i}")
    song["audio"] = f"./audio/{i:02}.mp3"
    song["phrases"] = sorted(phrases, key=lambda l: l["start_ms"])
    song["notes"] = sorted(notes, key=lambda n: n["start_ms"])
    song["harmony"] = harmonies(tracks)
    return song
