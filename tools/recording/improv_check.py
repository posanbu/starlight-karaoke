"""Compare the native excerpts and the published staff clock. Optionally render an ear check."""

import csv
import json
import sys
from collections import defaultdict, Counter
from improv import out, combined, review, P
from native import extract
from improv_parts import editions, titles

folder = review / "绝交即兴_20261215"
song = json.loads((P / "scores/02_wagamama-highway.json").read_text())
with (folder / "录音起音.csv").open(encoding="utf-8-sig") as f:
    ledger = list(csv.DictReader(f))
clock = song["staffClock"]


def original(t):
    for (a, b), (x, y) in zip(clock, clock[1:]):
        if a <= t <= x:
            return b + (y - b) * (t - a) / (x - a)
    raise ValueError(t)


def native(path):
    return [
        r
        for r in extract(path, song["barLengths"])
        if r[0] in (30, 31) or (r[0] == 20 and 94 <= r[1] <= 101)
    ]


def signature(rows):
    return Counter((st, m, t, h, p, tie) for st, m, t, h, p, _, _, tie, *_ in rows)


def midi(p):
    return 12 * (1 + int(p[-1])) + "C D EF G A B".index(p[0]) + p.count("♯") - p.count("♭")


def verify():
    master = native(folder / combined)
    # --roundtrip compares the merged file with a fresh save made by MuseScore.
    if "--roundtrip" in sys.argv:
        assert signature(master) == signature(native(out / "full-check.mscz"))
        print(len(master), "heads unchanged after MuseScore save")
    for group, (a, b, staves) in editions.items():
        for line in [[st] for st in staves] + ([staves] if len(staves) > 1 else []):
            name = titles[line[0]] if len(line) == 1 else "合奏"
            src = P / "成品/器乐分谱" / f"02_{group}_{name}_m{a}-{b}.mscz"
            notes = extract(src, [1920] * (b - a + 1))
            for n in notes:
                n[0] = line[n[0] - 1]
                n[1] += a - 1
            expected = signature(r for r in master if r[0] in line and a <= r[1] <= b)
            assert expected == signature(notes), (
                src,
                expected - signature(notes),
                signature(notes) - expected,
            )
            print(src.name, len(notes))
    raw = defaultdict(list)
    for st, m, t, h, p, _, _, tie, *_ in master:
        if m != 115 and not tie & 1:
            raw[st, m, t, h].append(p)
    paper = {}
    for b in song["backing"] + song["staffMusic"]:
        for part in b["parts"]:
            for t, h, p, tie, start, stop in part["notes"]:
                paper[part["staff"], b["m"], t, h] = (midi(p), start)
    for b in song["snare"]:
        for t, h, start, *_ in b["hits"]:
            paper[b["staff"], b["m"], t, h] = (48, start)
    deviations = []
    for row in ledger:
        st, m, t, h, at = (int(row[k]) for k in ("谱表", "原小节", "起tick", "长tick", "原轨ms"))
        key = (st, m, t, h)
        vals = raw.pop(key)
        if st != 31:
            assert sorted(vals) == sorted(map(int, row["实音MIDI"].split("+")))
        if not h:
            continue
        p, start = paper[key]
        assert p == max(vals), (key, p, vals)
        deviations.append(abs(original(start) - at))
    assert not raw and max(deviations) < 2, (raw, max(deviations))
    print(
        len(ledger),
        "attacks,",
        len(deviations),
        "web attacks, max clock roundtrip error %.3f ms" % max(deviations),
    )


def listen():
    # Left = original, right = short guide tones (bass sounds one octave higher).
    import numpy as np
    from scipy.io.wavfile import write
    from scoremap import audio

    rate = 22050
    for group, (a, b, _) in editions.items():
        items = [r for r in ledger if a <= int(r["原小节"]) <= b]
        t0 = min(int(r["原轨ms"]) for r in items) - 350
        end = max(int(r["原轨ms"]) for r in items) + 700
        track = audio(2, t0 / 1000, (end - t0) / 1000, rate)
        ref = np.zeros_like(track)
        for r in items:
            st = int(r["谱表"])
            idx = round((int(r["原轨ms"]) - t0) * rate / 1000)
            hz = (
                1600
                if st == 31
                else 440 * 2 ** ((max(map(int, r["实音MIDI"].split("+"))) - 69) / 12 + (st == 30))
            )
            span = {31: 0.04, 20: 0.13, 30: 0.29}[st]
            time = np.arange(round(rate * span)) / rate
            phase = 2 * np.pi * hz * time
            ref[idx : idx + len(time)] += (
                0.27
                * (np.sin(phase) + 0.34 * np.sin(2 * phase))
                * np.minimum(time * 500, 1)
                * np.exp(-4 * time / span)
            )
        write(out / f"{group}-sync.wav", rate, np.int16(np.clip(np.c_[track, ref], -1, 1) * 32766))


if __name__ == "__main__":
    verify()
    if "--listen" in sys.argv:
        listen()
