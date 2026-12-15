"""Compare all delivered MSCZ/MusicXML pairs against concert key changes read from the book.
Run from the 少歌 project. Does not write to the score folders.
Uses the original SSS transcription log and reads the local Muse Hub catalog when mounted.
"""

from pathlib import Path
import xml.etree.ElementTree as E, json, hashlib, sys
from zipfile import ZipFile
from collections import Counter, defaultdict
from fractions import Fraction as F

a = Path("转录工程/校对/06_SSS_全曲音高校验")
import os

base = Path(__file__).resolve().parents[2]
if not (base / a).is_dir():
    base = Path.cwd()
os.chdir(Path(os.environ.get("SCORE_ROOT", base)))
DT = {
    "long": F(4),
    "breve": F(2),
    "whole": F(1),
    "half": F(1, 2),
    "quarter": F(1, 4),
    "eighth": F(1, 8),
    "16th": F(1, 16),
    "32nd": F(1, 32),
    "64th": F(1, 64),
    "128th": F(1, 128),
    "256th": F(1, 256),
    "512th": F(1, 512),
    "1024th": F(1, 1024),
}


def voice_events(voice, bar_duration=F(1)):
    pos = F(0)
    factors = []
    for el in voice:
        yield el, pos
        if el.tag == "location":
            pos += F(el.findtext("fractions", "0"))
        elif el.tag == "Tuplet":
            factors.append(
                F(int(el.findtext("normalNotes")), int(el.findtext("actualNotes")))
            )
        elif el.tag == "endTuplet":
            factors.pop()
        elif el.tag in ("Chord", "Rest"):
            if (
                el.find("acciaccatura") is not None
                or el.find("appoggiatura") is not None
            ):
                continue
            typ = el.findtext("durationType")
            dur = (
                F(el.findtext("duration", str(bar_duration)))
                if typ == "measure" or el.find("duration") != None
                else DT[typ]
            )
            if el.find("duration") == None:
                dur *= sum(
                    (F(1, 2**i) for i in range(int(el.findtext("dots", "0")) + 1)), F(0)
                )
            for factor in factors:
                dur *= factor
            pos += dur


def native_ranges(staff):
    bars = [b for b in staff.findall("Measure") if b.find("multiMeasureRest") is None]
    result = []
    for m, bar in enumerate(bars, 1):
        for voice in bar.findall("voice"):
            for el, pos in voice_events(voice):
                if (
                    el.tag == "Spanner"
                    and el.get("type") == "Ottava"
                    and el.find("Ottava") is not None
                ):
                    kind = el.findtext("Ottava/subtype")
                    shift = {"8va": 12, "8vb": -12, "15ma": 24, "15mb": -24}[kind]
                    loc = el.find("next/location")
                    result.append(
                        (
                            m,
                            pos,
                            m + int(loc.findtext("measures", "0")),
                            pos + F(loc.findtext("fractions", "0")),
                            shift,
                        )
                    )
    return result


def offset_at(ranges, m, pos):
    return sum(shift for a, x, b, y, shift in ranges if (a, x) <= (m, pos) < (b, y))


scores = sorted(Path("成品").glob("*.mscz"))


def load(p):
    xp = (
        Path("中间产物/MusicXML") / p.name if p.parent == Path("成品") else p
    ).with_suffix(".musicxml")
    x = E.parse(xp).getroot()
    with ZipFile(p) as z:
        assert z.testzip() == None
        n = E.fromstring(z.read(next(i for i in z.namelist() if i.endswith(".mscx"))))
        audio = json.loads(z.read("audiosettings.json"))
    return x, n, audio


def bars(s):
    return [m for m in s.findall("Measure") if m.find("multiMeasureRest") is None]


import sqlite3

out = Path(os.environ.get("REPORT_DIR", base / "转录工程/校对/全谱复核_20261213"))
out.mkdir(parents=True, exist_ok=True)
dbdir = Path(os.environ.get("MUSE_INSTRUMENTS", Path(__file__).resolve().parents[2]/"private"/"instruments"))
try:
    db = sqlite3.connect("file:" + str(dbdir / ".instruments") + "?mode=ro", uri=True)
    dbs = {
        str(i): (dbdir / path, state)
        for i, path, state in db.execute("select id,path,state from instruments")
    }
except Exception as ex:
    dbs = {}
    print(ex)
seen = {}


def audio_scan(au, n):
    problems = []
    for t in au["tracks"]:
        r = t["in"]["resourceMeta"]
        if r["type"] == "muse_sampler_sound_pack":
            if r["id"] not in seen:
                location, status = dbs.get(r["id"], (None, 0))
                files = (
                    [f for f in location.glob("*.spx") if not f.name.startswith("._")]
                    if location
                    else []
                )
                seen[r["id"]] = bool(
                    status == 1 and files and all(f.stat().st_size > 0 for f in files)
                )
            if not seen[r["id"]]:
                problems.append((t["instrumentId"], "missing pack", r["id"]))
        if (
            any(t.get("soloMuteState", {}).values())
            or t["out"].get("volumeDb", 0) < -55
        ):
            problems.append((t["instrumentId"], "solo/mute/level"))
    if au["tracks"]:
        for pr in n.findall("Score/Part"):
            if not any(t["partId"] == pr.get("id") for t in au["tracks"]):
                problems.append((pr.get("id"), "unassigned"))
    return problems


def shape(p):
    return (
        p.findtext("step"),
        int(p.findtext("alter", "0")),
        int(p.findtext("octave")),
    )


def xml_measure(b, div, meter, tr):
    pos = F()
    last = F()
    peak = F()
    notes = []
    errs = []
    occ = defaultdict(list)
    for el in b:
        if el.tag == "attributes":
            div = int(el.findtext("divisions", str(div)))
            if el.find("time") != None:
                meter = (
                    int(el.findtext("time/beats")),
                    int(el.findtext("time/beat-type")),
                )
            for t in el.findall("transpose"):
                tr = int(t.findtext("chromatic", "0")) + 12 * int(
                    t.findtext("octave-change", "0")
                )
        if el.tag in ["forward", "backup"]:
            pos += F(int(el.findtext("duration")), 4 * div) * (
                1 if el.tag == "forward" else -1
            )
            if pos < 0:
                errs.append(("negative cursor", str(pos)))
        if el.tag == "note":
            dur = F(int(el.findtext("duration", "0")), 4 * div)
            voice = el.findtext("voice", "1")
            st = int(el.findtext("staff", "1"))
            if el.find("chord") == None:
                last = pos
                pos += dur
                if dur:
                    if any(t0 < pos and last < t1 for t0, t1 in occ[voice]):
                        errs.append(("voice overlap", voice, str(last)))
                    occ[voice].append((last, pos))
            if el.find("rest") == None:
                tpc = mid = None
                if el.find("pitch") != None:
                    let, alt, oct = shape(el.find("pitch"))
                    tpc = dict(C=14, D=16, E=18, F=13, G=15, A=17, B=19)[let] + 7 * alt
                    mid = (
                        12 * (oct + 1)
                        + dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[let]
                        + alt
                        + tr
                    )
                lyric = tuple(
                    "".join(t.itertext()).strip() for t in el.findall("lyric/text")
                )
                ties = tuple(sorted(t.get("type") for t in el.findall("tie")))
                notes.append((st, last, dur, mid, tpc, ties, lyric, voice))
        peak = max(pos, peak)
    if peak != F(*meter):
        errs.append(("measure length", str(peak), str(meter)))
    return div, meter, tr, notes, errs


def native_measure(b, si, m, met, ranges):
    notes = []
    errs = []
    if F(b.get("len", str(met))) != met:
        errs.append(("length override", b.get("len"), str(met)))
    for vi, v in enumerate(b.findall("voice")):
        pos = F()
        ratios = []
        occupied = []
        for el in v:
            if el.tag == "location":
                pos += F(el.findtext("fractions", "0"))
            elif el.tag == "Tuplet":
                ratios.append(
                    F(int(el.findtext("normalNotes")), int(el.findtext("actualNotes")))
                )
            elif el.tag == "endTuplet":
                ratios.pop()
            elif el.tag in ("Chord", "Rest"):
                typ = el.findtext("durationType")
                duration = (
                    F(el.findtext("duration", str(met)))
                    if el.find("duration") != None or typ == "measure"
                    else DT[typ] * (2 - F(1, 2 ** int(el.findtext("dots", "0"))))
                )
                if any(
                    el.find(k) != None
                    for k in (
                        "acciaccatura",
                        "appoggiatura",
                        "grace4",
                        "grace16",
                        "grace32",
                    )
                ):
                    duration = F()
                for r in ratios:
                    duration *= r
                if duration:
                    if any(t0 < pos + duration and pos < t1 for t0, t1 in occupied):
                        errs.append(("native overlap", vi, str(pos)))
                    occupied.append((pos, pos + duration))
                if el.tag == "Chord":
                    target = si + int(el.findtext("staffMove", "0"))
                    shift = offset_at(ranges, m, pos)
                    for i, note in enumerate(el.findall("Note")):
                        pitch = int(note.findtext("pitch"))
                        tpc = int(note.findtext("tpc2", note.findtext("tpc")))
                        if (7 * (int(note.findtext("tpc")) - 14) - pitch) % 12:
                            errs.append(("tpc", pitch, tpc))
                        ties = tuple(
                            sorted(
                                "start" if e.find("next") != None else "stop"
                                for e in note.findall('Spanner[@type="Tie"]')
                            )
                        )
                        lyric = (
                            tuple(
                                "".join(l.itertext()).strip()
                                for l in el.findall("Lyrics/text")
                            )
                            if i == 0
                            else ()
                        )
                        notes.append(
                            (
                                target,
                                pos,
                                duration,
                                pitch + shift,
                                tpc,
                                ties,
                                lyric,
                                str(vi + 1),
                            )
                        )
                pos += duration
        if ratios:
            errs.append(("native tuplet", vi))
        if vi == 0 and occupied and sum((y - x for x, y in occupied), F()) != met:
            errs.append(
                (
                    "duration sum",
                    vi,
                    str(sum((y - x for x, y in occupied), F())),
                    str(met),
                )
            )
        if occupied and (
            max(t[1] for t in occupied) > met or min(t[0] for t in occupied) < 0
        ):
            errs.append(("native length", vi, str(pos), str(met)))
        if vi == 0 and occupied and max(t[1] for t in occupied) < met:
            errs.append(("native short", vi, str(pos), str(met)))
    return notes, errs


# (starting bar, concert fifths, page in the source PDF), checked at the printed changes
KEY_MAP = {
    "01": [(1, -3, 5), (71, -4, 15), (75, -3, 16), (87, -4, 19), (93, -3, 21)],
    "02": [(1, -6, 31)],
    "03": [(1, 0, 59), (23, -3, 62), (262, -6, 76)],
    "04": [
        (1, -4, 83),
        (42, 1, 87),
        (58, -1, 89),
        (137, -3, 96),
        (166, -5, 100),
        (171, -6, 101),
        (186, -3, 104),
    ],
    "05": [
        (1, 1, 113),
        (9, -2, 113),
        (14, -3, 114),
        (63, 0, 120),
        (113, -3, 127),
        (126, 0, 128),
        (154, -3, 131),
        (166, -2, 133),
        (187, 1, 135),
        (286, -2, 144),
    ],
    "06": [
        (1, 2, 151),
        (42, 3, 155),
        (59, 0, 158),
        (82, 3, 162),
        (96, 1, 165),
        (109, -2, 168),
        (163, 1, 179),
    ],
}


def xml_octaves(part):
    starts = {}
    spans = []
    d = 1
    length = F(1)
    for m, bar in enumerate(part.findall("measure"), 1):
        t = F()
        for e in bar:
            if e.tag == "attributes":
                d = int(e.findtext("divisions", str(d)))
                if e.find("time") != None:
                    length = F(
                        int(e.findtext("time/beats")), int(e.findtext("time/beat-type"))
                    )
            if e.tag == "backup":
                t -= F(int(e.findtext("duration")), 4 * d)
            if e.tag == "forward" or (
                e.tag == "note" and e.find("chord") == None and e.find("grace") == None
            ):
                t += F(int(e.findtext("duration")), 4 * d)
            if e.tag == "direction" and e.find("direction-type/octave-shift") != None:
                s = e.find("direction-type/octave-shift")
                pos = t + F(int(e.findtext("offset", "0")), 4 * d)
                key = (int(e.findtext("staff", "1")), s.get("number", "1"))
                if s.get("type") == "stop":
                    a, b, delta = starts.pop(key)
                    end = (m + 1, F()) if pos == length else (m, pos)
                    spans.append((key[0], a, b, *end, delta))
                elif s.get("type") in ["up", "down"]:
                    assert key not in starts
                    starts[key] = (
                        m,
                        pos,
                        (1 if s.get("type") == "down" else -1)
                        * (12 if s.get("size") == "8" else 24),
                    )
    return starts, spans


def check_sss_log(x, detail, counts):
    import gzip, csv

    rows = Counter()
    parts = Counter()
    with gzip.open(base / a / "全曲逐音校验.tsv.gz", "rt", encoding="utf-8-sig") as f:
        it = csv.reader(f, delimiter="\t")
        next(it)
        for t in it:
            if t[10] == "删除多录音":
                counts["sss_deletions"] += 1
                continue
            rows[(t[2], int(t[3]), int(t[4]), F(t[6]), F(t[7]), t[9])] += 1
    for q in x.findall("part"):
        pid = q.get("id")
        d = 1
        for m, bar in enumerate(q.findall("measure"), 1):
            pos = last = F()
            for e in bar:
                if e.tag == "attributes":
                    d = int(e.findtext("divisions", str(d)))
                elif e.tag == "backup":
                    pos -= F(int(e.findtext("duration")), d)
                elif e.tag == "forward":
                    pos += F(int(e.findtext("duration")), d)
                elif e.tag == "note":
                    dur = F(int(e.findtext("duration", "0")), d)
                    if e.find("chord") == None:
                        last = pos
                        pos += dur
                    if e.find("pitch") != None:
                        s, alter, octave = shape(e.find("pitch"))
                        nt = (
                            s
                            + ("#" * alter if alter > 0 else "b" * (-alter))
                            + str(octave)
                        )
                        parts[
                            "tam" if pid == "glock" else pid,
                            m,
                            int(e.findtext("staff", "1")),
                            last,
                            dur,
                            nt,
                        ] += 1
    counts["sss_log_matched"] = sum((rows & parts).values())
    if parts != rows:
        detail["sss_history"] = [
            sum((rows - parts).values()),
            list((rows - parts).elements())[:4],
            list((parts - rows).elements())[:4],
        ]


def check_tie_endpoints(n, detail, counts):
    for idx, s in enumerate(n.findall("Score/Staff"), 1):
        starts = Counter()
        ends = Counter()
        for m, bar in enumerate(bars(s), 1):
            for vi, v in enumerate(bar.findall("voice")):
                for ch, pos in voice_events(v):
                    if ch.tag != "Chord":
                        continue
                    for note in ch.findall("Note"):
                        for sp in note.findall("Spanner[@type='Tie']"):
                            branch = "next" if sp.find("next") != None else "prev"
                            loc = sp.find(branch + "/location")
                            if loc == None:
                                detail["tie_reference"].append([idx, m, branch])
                                continue
                            left = (m, pos)
                            right = (
                                m + int(loc.findtext("measures", "0")),
                                pos + F(loc.findtext("fractions", "0")),
                            )
                            k = (vi, note.findtext("pitch"))
                            if branch == "next":
                                starts[k, left, right] += 1
                            else:
                                ends[k, right, left] += 1
        counts["native_tie_pairs"] += sum((starts & ends).values())
        if starts != ends:
            detail["native_tie_endpoints"].append(
                (
                    idx,
                    sum((starts - ends).values()),
                    list((starts - ends).elements())[:2],
                    list((ends - starts).elements())[:2],
                )
            )


def audit(p):
    x, n, au = load(p)
    detail = defaultdict(list)
    counts = Counter()
    if p.name.startswith("06") and len(n.findall("Score/Staff")) > 2:
        check_sss_log(x, detail, counts)
    check_tie_endpoints(n, detail, counts)
    for nt in n.findall("Score/Staff/Measure/voice/Chord/Note[Accidental]"):
        tpc = int(nt.findtext("tpc2", nt.findtext("tpc")))
        counts["native_accidentals"] += 1
        if {
            "accidentalNatural": 0,
            "accidentalFlat": -1,
            "accidentalSharp": 1,
            "accidentalDoubleFlat": -2,
            "accidentalDoubleSharp": 2,
        }.get(nt.findtext("Accidental/subtype")) != (tpc - 13) // 7:
            detail["native_accidental"].append(nt.findtext("eid"))
    issues = audio_scan(au, n)
    if issues:
        detail["audio"] = issues
    keyevents = defaultdict(list)
    global_meter = {}
    vocals = defaultdict(list)
    parts = x.findall("part")
    ns = n.findall("Score/Staff")
    native_parts = n.findall("Score/Part")
    entry = [
        (q.get("id"), q)
        for q in parts
        if not (p.name.startswith("06") and q.get("id") == "glock")
    ]
    assert len(entry) == len(native_parts)
    index = 0
    mbars = len(parts[0].findall("measure"))
    for (part, q), pr in zip(entry, native_parts):
        num = len(pr.findall("Staff"))
        ss = ns[index : index + num]
        index += num
        sbs = [bars(st) for st in ss]
        ranges = [native_ranges(st) for st in ss]
        assert all(len(bl) == mbars for bl in sbs)
        assert len(q.findall("measure")) == mbars
        starts, xml_sp = xml_octaves(q)
        native_sp = [(k + 1,) + e for k, r in enumerate(ranges) for e in r]
        counts["octave_spans"] += len(native_sp)
        if starts or sorted(native_sp) != sorted(xml_sp):
            detail["octaves"].append((part, str(starts), xml_sp, native_sp))
        nk = [(0, 0)] * num
        xk = [None] * num
        per = [False] * num
        tc = td = tr = 0
        div = 1
        meter = (4, 4)
        clock = F()
        active = {}
        nt = [None] * num
        gl = (
            x.find("part[@id='glock']")
            if part == "tam" and p.name.startswith("06")
            else None
        )
        if gl != None:
            gbs = gl.findall("measure")
        midi = {
            mi.get("id"): int(mi.findtext("midi-unpitched")) - 1
            for mi in x.findall(
                "part-list/score-part[@id='" + part + "']/midi-instrument"
            )
            if mi.find("midi-unpitched") != None
        }
        for m, xb in enumerate(q.findall("measure"), 1):
            if gl != None:
                assert len(gbs) == mbars
                other = gbs[m - 1] if m < 208 else xb
                assert not any(e.find("rest") == None for e in other.findall("note"))
                if m >= 208:
                    xb = gbs[m - 1]
            div, meter, tr, xe, ei = xml_measure(xb, div, meter, tr)
            if global_meter.setdefault(m, meter) != meter:
                detail["cross_meter"].append((part, m, meter, global_meter[m]))
            nbnotes = []
            met = F(*meter)
            for e in xb.findall("note[pitch]"):
                if e.find("accidental") != None:
                    counts["explicit_accidentals"] += 1
                    if {
                        "sharp": "1",
                        "natural": "0",
                        "flat": "-1",
                        "double-sharp": "2",
                        "flat-flat": "-2",
                    }.get(e.findtext("accidental")) != e.findtext("pitch/alter", "0"):
                        detail["accidental"].append((part, m, shape(e.find("pitch"))))
            counts["dense_chords"] += sum(
                len(c.findall("Note")) >= 3
                for bs in sbs
                for c in bs[m - 1].findall("voice/Chord")
            )
            for e in ei:
                detail["xml_structure"].append((part, m, *e))
            for aa in xb.findall("attributes"):
                for t in aa.findall("transpose"):
                    tc = int(t.findtext("chromatic", "0"))
                    td = int(t.findtext("diatonic", "0"))
            for j, bs in enumerate(sbs):
                nb = bs[m - 1]
                for k in xb.findall("attributes/key"):
                    if k.get("number") in [None, str(j + 1)]:
                        xk[j] = int(k.findtext("fifths", "0"))
                        keyevents[part].append((m, j + 1, xk[j]))
                for cl in xb.findall("attributes/clef"):
                    if cl.get("number") in [None, str(j + 1)]:
                        per[j] = cl.findtext("sign") == "percussion"
                for k in nb.findall(".//KeySig"):
                    c = int(k.findtext("concertKey", "0"))
                    nk[j] = (c, int(k.findtext("actualKey", str(c))))
                for t in nb.findall(".//TimeSig"):
                    nt[j] = (int(t.findtext("sigN", "0")), int(t.findtext("sigD", "0")))
                if nt[j] and nt[j] != meter:
                    detail["time"].append((part, m, j + 1, meter, nt[j]))
                if xk[j] != None and not per[j]:
                    counts["key_bars"] += 1
                    expect = (xk[j] + 7 * tc - 12 * td, xk[j])
                    concert = [
                        value
                        for first, value, page in KEY_MAP[p.name[:2]]
                        if first <= m
                    ][-1]
                    # The original omits key signatures on timpani, except in song 05.
                    if part == "ti" and not p.name.startswith("05"):
                        concert = 0
                    if expect[0] != concert:
                        detail["source_key"].append(
                            (part, m, j + 1, concert, expect[0])
                        )
                    if nk[j] != expect:
                        detail["key"].append((part, m, j + 1, expect, nk[j]))
                ne, ni = native_measure(nb, j + 1, m, met, ranges[j])
                for e in ni:
                    detail["native_structure"].append((part, m, j + 1, *e))
                nbnotes.extend(ne)
            if any(e[3] == None for e in xe):
                nts = [q for q in xb.findall("note") if q.find("rest") == None]
                assert len(nts) == len(xe)
                pc = Counter()
                rhythm = Counter()
                for el, e in zip(nts, xe):
                    value = (
                        midi.get(el.find("instrument").get("id"))
                        if e[3] == None
                        else e[3]
                    )
                    key = (e[0], e[1], e[2], e[5])
                    if value == None:
                        rhythm[key] += 1
                        counts["rhythm_symbols"] += 1
                    else:
                        pc[key + (value,)] += 1
                        if e[3] == None:
                            counts["percussion_midi"] += 1
                pn = Counter((e[0], e[1], e[2], e[5], e[3]) for e in nbnotes)
                remain = Counter(k[:-1] for k in (pn - pc).elements())
                if pc - pn or remain != rhythm:
                    detail["percussion"].append(
                        (
                            part,
                            m,
                            list((pc - pn).elements())[:2],
                            list((pn - pc).elements())[:2],
                        )
                    )
            if p.name.startswith("04") and part == "hp" and m in [152, 199, 207]:
                assert len(xe) == len(nbnotes) == 7
                assert [e[:1] + e[3:7] for e in xe] == [
                    e[:1] + e[3:7] for e in nbnotes
                ] and all(e[2] == 0 for e in xe)
                counts["harp_grace_tuplet"] += len(xe)
                nbnotes = [(e[0], q[1], q[2]) + e[3:] for e, q in zip(nbnotes, xe)]
            for st, pos, dur, pitch, tpc, ties, lyric, v in xe:
                if pitch == None:
                    continue
                k = (v, pitch)
                if "stop" in ties:
                    prev = active.pop(k, None)
                    if prev == None or prev[0] != clock + pos:
                        detail["tie_chain"].append(
                            (part, m, k, "stop", prev, clock + pos)
                        )
                elif k in active:
                    detail["tie_chain"].append(
                        (part, m, k, "missing stop", active.pop(k))
                    )
                if "start" in ties:
                    active[k] = (clock + pos + dur, m)
            clock += met
            counts["part_bars"] += 1
            counts["noteheads"] += len(nbnotes)
            counts["pitch_xml"] += sum(e[3] != None for e in xe)
            counts["unpitched"] += sum(e[3] == None for e in xe)
            counts["lyric"] = counts["lyric"] + sum(len(e[6]) for e in xe)
            counts["tied_starts"] += sum("start" in e[5] for e in xe)
            if part.startswith("vo"):
                counts["vocal_notes"] += len(nbnotes)
            if part.startswith("vo"):
                vocals[part].extend((m,) + e[:-1] for e in nbnotes)
            for name, fields in [
                ("staff_count", [0]),
                ("onset_duration", [0, 1, 2]),
                ("pitch", [0, 1, 2, 3]),
                ("spelling", [0, 1, 2, 3, 4]),
                ("tie", [0, 1, 2, 3, 5]),
                ("lyric", [0, 1, 2, 6]),
            ]:
                if name == "lyric" and not part.startswith("vo"):
                    continue

                def key(e):
                    return tuple(e[k] for k in fields)

                exp = Counter(key(e) for e in xe if not (3 in fields and e[3] == None))
                act = Counter(key(e) for e in nbnotes)
                if 3 in fields and len(exp) == 0:
                    continue
                if exp - act or (sum(exp.values()) == len(xe) and act - exp):
                    detail[name].append(
                        (
                            part,
                            m,
                            list((exp - act).elements())[:10],
                            list((act - exp).elements())[:10],
                        )
                    )
        for k, v in active.items():
            detail["tie_chain"].append((part, v[1], k, "open"))
    assert index == len(ns)
    result = dict(
        source_key_changes=KEY_MAP[p.name[:2]],
        file=p.name,
        xml_sha256=hashlib.sha256(
            Path("中间产物/MusicXML", p.stem + ".musicxml").read_bytes()
        ).hexdigest(),
        sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
        bars=mbars,
        parts=len(native_parts),
        staves=len(ns),
        tracks=len(au["tracks"]),
        musesounds=sum(
            t["in"]["resourceMeta"]["type"] == "muse_sampler_sound_pack"
            for t in au["tracks"]
        ),
        statistics=counts,
        flags=detail,
        keys=keyevents,
    )
    print(
        p.name, mbars, counts, dict((k, len(v)) for k, v in detail.items()), flush=True
    )
    for k, rec in detail.items():
        print(k, str(rec[:2])[:160], flush=True)
    return result, vocals


if __name__ == "__main__":
    reports = []
    vv = {}
    for j, p in enumerate(scores):
        report, voc = audit(p)
        reports.append(report)
        if p.name.startswith("06"):
            vv[j] = voc
        (out / "逐谱校验.json").write_text(
            json.dumps(reports, ensure_ascii=False, default=str, indent=1)
        )
    for j, v in vv.items():
        print("SSS vocal match", j, v == vv[5])
        assert v == vv[5]
    print("packs", sum(seen.values()), len(seen))
    assert len(scores) == 7 and len(vv) == 2
    if any(r["flags"] for r in reports):
        sys.exit(1)
