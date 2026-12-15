"""Reduce six local MuseScore scores to local candidates. Never write to docs."""

import hashlib
import argparse
from native import extract
from bass import support
import highway
from score import ROOT, SONGS, project, write_source, filename, compact, render, interval
import csv, json, re
from collections import defaultdict, Counter
from types import SimpleNamespace as Obj
from itertools import chain

if not __debug__:
    raise SystemExit("Alignment checks require Python without -O")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--variants", action="store_true", help="Include the optional MEDAL transcription in the preview"
)
options = parser.parse_args()
base = ROOT / "config"
root = ROOT / "build"
if options.variants:
    root = root / "variants"
dest = root / "timeline"
out = root / "scores"
for directory in (dest, out, root / "字幕"):
    directory.mkdir(parents=True, exist_ok=True)


def read(p):
    return json.loads(p.read_text(encoding="utf-8"))


def write(p, x):
    p.write_text(json.dumps(x, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def table(name, header, rows):
    with (dest / (name + ".csv")).open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        cols = header.split()
        w.writerow(cols)
        for v in rows:
            assert len(v) == len(cols), (name, v)
            w.writerow(v)


titles = ["", "Baroque", "绝交", "MEDAL", "ペン・力・刀", "美しき人", "SSS"]
roles = [
    "",
    ["奈奈"],
    ["香子", "双叶"],
    ["真昼", "光"],
    ["纯那", "奈奈"],
    ["真矢", "克洛迪娜"],
    ["华恋", "光"],
]


def config(name):
    with (base / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if options.variants and name == "缩谱编配":
        rows.append(dict(曲号="3", 首小节="239", 末小节="244", 补充声部="-"))
    if name == "器乐选句":
        # Preview the candidate piano and saxophone alongside the current reduction.
        for row in rows:
            if options.variants and row["曲号"] == "3" and row["首小节"] == "248":
                row["末小节"] = "251"
            if options.variants and row["曲号"] == "3" and row["首小节"] == "254":
                row["谱表顺序"] = "29,24,25"
        for i, a, b, staff in [(3, 239, 244, 19), (3, 252, 253, 29)]:
            if i == 3 and not options.variants:
                continue
            rows.append(dict(曲号=str(i), 首小节=str(a), 末小节=str(b), 谱表顺序=str(staff)))
        rows.sort(key=lambda row: (int(row["曲号"]), int(row["首小节"])))
    return rows


palette = {r["角色"]: dict(base=r["代表色"], text=r["夜间文字色"]) for r in config("代表色")}
assert set(palette) == set(chain.from_iterable(roles[1:]))
assert all(re.fullmatch(r"#[0-9A-Fa-f]{6}", v) for row in palette.values() for v in row.values())
retime = {(int(r["曲号"]), int(r["小节"])): r for r in config("小节校时")}
link = {r["音ID"]: r for r in config("连读")}
sections = {}
for l in (base / "分行.txt").read_text(encoding="utf-8").splitlines():
    if not l:
        continue
    if re.fullmatch(r"\d+\.\d+", l):
        cur = sections[tuple(map(int, l.split(".")))] = []
    else:
        cur.append(l)
# 在原谱的延长符号中，只有这些是显示词的一部分。同一音上的短接字另存提示时间。
long_vowels = {(1, 23, 50, 0), (3, 23, 66, 480), (3, 23, 85, 1200), (6, 23, 114, 480)}


def shown(i, s, m, t, l):
    if (i, s, m, t) in long_vowels:
        return "ー"
    if (i, s, m, l) == (4, 22, 202, "ぺ"):
        return "ペ"
    if l in ("-", "ー", "ーー", ""):
        return ""
    if i == 6 and m in range(139, 147):
        return l.split()[0]
    return "が" if l == "がー" else l.lstrip("ー")


# 每项格式为原始专辑的绝对毫秒值。先保留线性折算稿，再对有听辨依据的局部做独立修整。
guides = {}


def guide(i, tracks, m, starts, ends):
    for s in tracks:
        for t, (a, b) in zip(starts, ends):
            guides[i, s, m, t] = (a, b)


guide(
    3,
    [22],
    199,
    [0, 960, 1200, 1680],
    [(287680, 288795), (288795, 289070), (289070, 289635), (289635, 289910)],
)
guide(
    3,
    [22],
    200,
    [0, 480, 960, 1200, 1440],
    [(289910, 290260), (290420, 290990), (290990, 291280), (291320, 291640), (291640, 292100)],
)
guide(3, [22], 201, [0], [(292100, None)])
guide(5, [29], 177, [960], [(None, 416250)])
guide(
    5,
    [29],
    178,
    [0, 160, 320, 480],
    [(416250, 416540), (416540, 416830), (416830, 417130), (417130, 419450)],
)
guide(5, [28, 29], 315, [960], [(594000, 594870)])
guide(5, [28, 29], 316, [0, 1440], [(594870, 596410), (596830, 597500)])
guide(5, [28, 29], 317, [0, 480, 960], [(597500, 598240), (598240, 599010), (599010, 601270)])
guide(5, [28, 29], 318, [0], [(601270, 603000)])
guide(6, [24], 119, [1440, 1680], [(None, 262450), (262450, 262700)])
guide(6, [23], 119, [1680], [(262450, 262700)])
guide(
    6,
    [23, 24],
    120,
    [0, 240, 480, 600, 840, 960],
    [
        (262700, 262820),
        (262820, 263060),
        (263060, 263180),
        (263180, 263350),
        (263350, 263560),
        (263560, 264010),
    ],
)
variants = {}
edits = {}
with (base / "校时.csv").open(encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        key = row["音ID"]
        assert key not in edits, key
        edits[key] = tuple(int(row[k]) if row[k].strip() else None for k in ["起ms", "止ms"])


def pc(tpc):
    letter = "FCGDAEB"[(tpc + 1) % 7]
    alt = (tpc + 1) // 7 - 2
    return letter + "♯" * alt + "♭" * (-alt)


def pitch(tpc, p):
    alt = (tpc + 1) // 7 - 2
    assert (p - 7 * (tpc - 14)) % 12 == 0
    return pc(tpc) + str((p - alt) // 12 - 1)


def hz(p):
    return round(440 * 2 ** ((p - 69) / 12), 3)


# 原调号只作出处记录。演唱用每段和声的参照音，关系小调唱 6。
regions = defaultdict(list)
for row in config("和声分段"):
    i = int(row["曲号"])
    m = int(row["起始小节"])
    key = row["无点1音名"]
    fifths = next(n for n in range(-7, 8) if pc(14 + n) == key)
    assert m > regions[i][-1][0] if regions[i] else m == 1
    regions[i].append((m, fifths, row["调性中心"], row["和声依据"]))


def move_key(fifths):
    # 用调号对应的大调为 1，小调主音取 6。把无点 1 放在 G3 到 G♭4 范围。
    root_midi = 55 + (60 + 7 * fifths - 55) % 12
    return pitch(14 + fifths, root_midi), root_midi


def relative(d, ev):
    _, fifths, ev.center, _ = next(r for r in reversed(d.regions) if r[0] <= ev.bar)
    tonic, num = move_key(fifths)
    ev.tonic = tonic
    if ev.midi is None:
        ev.degree = None
        ev.octave = None
        ev.solfa = None
        return

    def diatonic(n):
        return 7 * int(n[-1]) + "CDEFGAB".index(n[0])

    octv, j = divmod(diatonic(ev.pitch) - diatonic(tonic), 7)
    delta = ev.midi - num - 12 * octv - (0, 2, 4, 5, 7, 9, 11)[j]
    assert abs(delta) <= 2, (ev.id, delta)
    acc = "♭" * (-delta) + "♯" * delta
    ev.degree = acc + str(j + 1)
    ev.octave = octv
    ev.solfa = acc + ("do", "re", "mi", "fa", "sol", "la", "si")[j]


def ticks(d, m, t):
    a, b = d.tim[m - 1][:2]
    L = d.length[m - 1]
    assert 0 <= t <= L and a is not None
    return round((a + (b - a) * t / L) * 1000)


def changes(i, d, ext):
    inst = defaultdict(list)
    for s, m, t, name, kind in ext["instrument_changes"]:
        inst[s].append(((m, t), name, kind))
    return inst


def build_notes(i, d, extra):
    inst = changes(i, d, extra)
    voices = {s: [] for s in d.vo}
    # 普通八分的中点按 3 比 2 试听。整拍中有十六分、三连音或其他细分时不改。
    beats = defaultdict(set)
    for s, m, t, h, *_ in d.notes:
        if i == 2 and s in voices and (67 <= m < 116 or m >= 195):
            for x in (t, t + h):
                beats[m, x // 480].add(x % 480)
    for s, m, t, h, p, l, v, tie, tpc, head, play in d.notes:
        a = ticks(d, m, t)
        b = ticks(d, m, t + h)
        if s not in voices:
            if not h or not play or head in ("cross", "slash"):
                continue
            part = d.names[s]
            kind = ""
            if d.grp[s] == "打击":
                part = part.split(" / ")[0]
                kind = "定音" if part in ("Timpani", "Tubular Bells", "Glockenspiel") else ""
            for pos, nm, tech in inst[s]:
                if pos <= (m, t):
                    part = nm
                    kind = tech
            if d.grp[s] == "打击" and not (kind == "定音" or kind.startswith("pitched-percussion.")):
                continue
            if i == 2:
                a, b = highway.synced(d, s, m, t, h, ticks)
            instruments.append(
                [i, m, t, h, a, b, s, v + 1, d.grp[s], part, pitch(tpc, p), p, hz(p), tie]
            )
            continue
        pos = (i, s, m, t)
        raw_start, raw_end = a, b
        if (i, m) in retime:
            before, after = d.grid[m - 1][:2]

            def raw(x):
                return round((before + (after - before) * x / d.length[m - 1]) * 1000)

            raw_start, raw_end = raw(t), raw(t + h)

        def swing(x):
            if x % 480 == 240 and 240 in beats[m, x // 480] and beats[m, x // 480] <= {0, 240}:
                return ticks(d, m, x + 48)
            return ticks(d, m, x)

        start, end = swing(t), swing(t + h)
        precision = "拍位估算" if (start, end) == (a, b) else "摇摆估算"
        if pos in guides:
            u, z = guides[pos]
            start = u or start
            end = z or end
            precision = (
                "同拍参照"
                if i == 6 and s == 23
                else "相邻衔接" if (i, m) in [(3, 199), (3, 201), (5, 177)] else "局部跟听"
            )
        no = not play or head in ("cross", "slash")
        unit = shown(*pos, l)
        ev = Obj(
            id=f"{i:02}.{s}.{m}.{t}",
            role=d.who[s],
            staff=s,
            bar=m,
            tick=t,
            duration=h,
            score=l,
            unit=unit,
            alternative=variants.get(pos),
            tie=tie,
            pitch=None if no else pitch(tpc, p),
            midi=None if no else p,
            hz=None if no else hz(p),
            grid_start_ms=raw_start,
            grid_end_ms=raw_end,
            start_ms=start,
            end_ms=end,
            timing=precision,
        )
        if ev.id in edits:
            u, z = edits.pop(ev.id)
            if u is not None:
                ev.start_ms = u
            if z is not None:
                ev.end_ms = z
            ev.timing = "人工校时"
        assert ev.end_ms > ev.start_ms >= 0
        if ev.id in link:
            row = link.pop(ev.id)
            cut = int(row["尾字起ms"])
            assert row["前字"] + row["尾字"] == unit and ev.start_ms < cut < ev.end_ms
            ev.tail = dict(start_ms=cut, unit=row["尾字"])
        relative(d, ev)
        voices[s].append(ev)
    return voices


def phrases(i, s, track):
    index = 0
    for j, line in enumerate(sections[i, s], 1):
        begin = index
        cursor = 0
        lineid = f"{i:02}.{s}.{j:02}"
        active = ""
        while index < len(track):
            ev = track[index]
            unit = ev.unit
            if cursor == len(line) and unit:
                break
            if unit:
                k = cursor
                while cursor < len(line) and line[cursor] == " ":
                    cursor += 1
                assert line[cursor:].startswith(unit), (ev.id, line, cursor, unit)
                cursor += len(unit)
                ev.display = line[k:cursor]
                active = unit
            else:
                ev.display = ""
            ev.sung = active
            ev.phrase = lineid
            index += 1
        assert cursor == len(line) and active and index > begin, (line, cursor, active)
        evs = track[begin:index]
        for note in evs:
            if note.unit:
                head = note
            head.word_end_ms = note.end_ms
        first = evs[0]
        last = evs[-1]
        assert first.unit
        alt = "".join(
            e.display if e.alternative is None else (" " if e.alternative == "a" else "") + e.alternative
            for e in evs
        )

        yield Obj(
            id=lineid,
            staff=s,
            role=first.role,
            first_bar=first.bar,
            last_bar=last.bar,
            start_ms=first.start_ms,
            end_ms=last.end_ms,
            text=line,
            alternative=alt if alt != line else None,
            notes=[e.id for e in evs],
        )
    assert index == len(track)


def pairs(i, tracks):
    if len(tracks) != 2:
        return []
    left, right = tracks.values()
    res = []
    j = k = 0
    while j < len(left) and k < len(right):
        a, b = left[j], right[k]
        start = max(a.start_ms, b.start_ms)
        end = min(a.end_ms, b.end_ms)
        if start < end and a.midi is not None and b.midi is not None:
            diff = b.midi - a.midi
            high = a.role if diff < 0 else b.role if diff > 0 else "同音"
            low = b.role if diff < 0 else a.role if diff > 0 else "同音"
            res.append(
                dict(
                    start_ms=start,
                    end_ms=end,
                    a=a.id,
                    b=b.id,
                    upper=high,
                    lower=low,
                    semitones=abs(diff),
                    interval=interval(a, b),
                )
            )
            duo.append(
                [
                    i,
                    start,
                    end,
                    a.bar,
                    b.bar,
                    a.role,
                    a.sung,
                    a.pitch,
                    a.midi,
                    b.role,
                    b.sung,
                    b.pitch,
                    b.midi,
                    high,
                    low,
                    interval(a, b),
                    abs(diff),
                    a.id,
                    b.id,
                    a.tonic,
                    a.degree,
                    a.octave,
                    b.tonic,
                    b.degree,
                    b.octave,
                ]
            )
        if a.end_ms <= b.end_ms:
            j += 1
        if b.end_ms <= a.end_ms:
            k += 1
    return res


def ass_clock(cs):
    m, sec = divmod(cs, 6000)
    h, m = divmod(m, 60)
    return f"{h}:{m:02}:{sec//100:02}.{sec%100:02}"


def syllables(ln, notes):
    for k in ln.notes:
        n = notes[k]
        if not n.display:
            continue
        tail = getattr(n, "tail", None)
        if tail:
            yield (n.id, n.start_ms, n.display[: -len(tail["unit"])], "起字")
            yield (n.id, tail["start_ms"], tail["unit"], "短接")
        else:
            yield (n.id, n.start_ms, n.display, "起字")


def ass(i, d, vs, lines, notes):
    # 保持角色行固定。每次进字以绝对时间取整，延音只延长已有字。
    out = [
        "[Script Info]",
        "Title: " + titles[i],
        "ScriptType: v4.00+",
        "PlayResX: 1920",
        "PlayResY: 1080",
        "WrapStyle: 2",
        "ScaledBorderAndShadow: yes",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    ]
    for k, s in enumerate(vs):
        rgb = palette[d.who[s]]["base"]
        color = "&H00" + rgb[5:7] + rgb[3:5] + rgb[1:3]
        standby = "&H00FFFFFF" if d.who[s] != "真矢" else "&H009D8879"
        out.append(
            f"Style: V{s},Hiragino Sans,60,{color},{standby},&H001A1313,&H80000000,-1,0,0,0,100,100,1,0,1,4,1,2,55,55,{86+94*(len(vs)-1-k)},1"
        )
    out += [
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    prev = defaultdict(int)
    for ln in lines:
        seq = list(syllables(ln, notes))
        cs = lambda x: (x + 5) // 10
        ts = [cs(e[1]) for e in seq] + [cs(ln.end_ms)]
        start = max(prev[ln.staff], ts[0] - 55)
        prev[ln.staff] = ts[-1]
        txt = (r"{\k%d}" % (ts[0] - start)) if ts[0] > start else ""
        for idx, e in enumerate(seq):
            stop = min(notes[e[0]].word_end_ms, seq[idx + 1][1] if idx + 1 < len(seq) else ln.end_ms)
            dur = cs(stop) - ts[idx]
            assert dur > 0
            # 间隔保留，但不参与扫色和连读计时。
            noteid, onset, unit, kind = e
            blank = unit[: len(unit) - len(unit.lstrip())]
            if blank:
                txt += r"{\k0}" + blank
            txt += r"{\kf%d}" % dur + unit.lstrip()
            if cs(stop) < ts[idx + 1]:
                txt += r"{\k%d}" % (ts[idx + 1] - cs(stop))
            articulation.append(
                [
                    i,
                    ln.role,
                    ln.id,
                    noteid,
                    unit.strip(),
                    onset,
                    stop,
                    kind,
                    len(blank),
                    palette[ln.role]["base"],
                ]
            )
        out.append(
            f"Dialogue: 0,{ass_clock(start)},{ass_clock(ts[-1])},V{ln.staff},{ln.role},0,0,0,,{txt}"
        )
    (root / "字幕" / (f"{i:02}_" + titles[i] + ".ass")).write_text(
        "\n".join(out) + "\n", encoding="utf-8-sig"
    )


instruments = []
textrows = []
events = []
duo = []
packs = []
bars = []
metadata = [read(base / "native" / f"{i:02}.json") for i in SONGS]
extra = [dict(instrument_changes=m["instrument_changes"]) for m in metadata]
keydata = []
tunes = []
articulation = []
cues = []
reduced = []
settings = {}
for r in config("缩谱编配"):
    i, a, b = [int(r[k]) for k in ["曲号", "首小节", "末小节"]]
    groups = r["补充声部"].split("/")
    # 加号指定同节奏下声部，和主句共用符干，仍保留各自的实音与同奏来源。
    lower = int(groups.pop(0)) if groups[0].startswith("+") else None
    layers = [list(map(int, g.split(","))) for g in groups if g != "-"]
    assert len(layers) <= 4
    for m in range(a, b + 1):
        assert (i, m) not in settings
        settings[i, m] = (a, layers, lower)


def short(part, names):
    if part in ("Violin I", "Violin II"):
        return "第一小提琴" if part == "Violin I" else "第二小提琴"
    return next((names[n] for n in sorted(names, key=len, reverse=True) if part.startswith(n)), part)


def read_lane(rows, s, bottom, names):
    voice = min(r[7] for r in rows)
    events = []
    end = 0
    for r in sorted(
        (r for r in rows if r[7] == voice), key=lambda r: (r[2], r[11] if bottom else -r[11])
    ):
        t, h = r[2:4]
        if t < end - 1:
            continue
        events.append([t, h, r[10], r[11], r[13], r[4], r[5]])
        end = t + h
    return dict(staff=s, voice=voice, name=short(rows[0][9], names), notes=events)


drumRows = []
stroke = {
    (int(r["曲号"]), int(r["谱表"]), int(r["小节"]), int(r["起tick"])): (
        int(r["滚奏细分"]),
        int(r["重音"]),
    )
    for r in config("小军鼓奏法")
}


def snare_track(i, d, extra):
    # 按实际换乐器标记划分，不能仅凭某一行谱表或通道号推断鼓种。
    changes = defaultdict(list)
    for s, m, t, name, tech in extra["instrument_changes"]:
        changes[s].append((m, t, name))
    drums = {}
    graces = Counter()
    for s, m, t, h, p, l, v, tie, tpc, head, play in d.notes:
        if d.grp[s] != "打击" or not play:
            continue
        name = next(
            (n for mm, tt, n in reversed(changes[s]) if (mm, tt) <= (m, t)), d.names[s].split(" / ")[0]
        )
        if name == "Drums":
            # A single unpitched line. Do not report the kit as a snare drum.
            a,b = highway.synced(d, s, m, t, h, ticks)
            drums.setdefault(m,dict(m=m, staff=s, name="鼓组", hits=[]))["hits"].append([t,h,a,b,0,0,0])
            continue
        if name != "Snare Drum":
            continue
        assert p == 38 and not tie
        if h == 0:
            graces[s, m, t] += 1
            continue
        a, b = ticks(d, m, t), ticks(d, m, t + h)
        roll, accent = stroke.pop((i, s, m, t), (0, 0))
        grace = graces.pop((s, m, t), 0)
        hit = [t, h, a, b, grace, roll, accent]
        drums.setdefault(m, dict(m=m, staff=s, hits=[]))["hits"].append(hit)
        drumRows.append([i, s, m, *hit])
    assert not graces
    return list(drums.values())


# 原谱标 solo 的起点与缩谱中保留该独奏的区域。结束位置按乐句及乐器交接划分。
def solo_track(i):
    return [
        [int(r[x]) for x in ("首小节", "末小节", "谱表")]
        for r in config("独奏提示")
        if int(r["曲号"]) == i
    ]


def background(i, d, pages, bybar, names):
    # 先选一至两条伴奏，低音另从完整谱表选取。优先沿用邻接缩谱中的声部，旋律仍取原谱实音。
    selected = {b["m"]: b for b in pages}
    wanted = solo_track(i)
    result = []
    last = []
    for m, (a, b, *_) in enumerate(d.tim, 1):
        if a is None:
            continue
        if m in selected:
            last = [p["staff"] for p in selected[m]["parts"]]
            continue
        available = {s for s in range(1, len(d.names)) if bybar.get((m, s))}
        if not available:
            continue
        if i == 2 and len(available)>1:
            # Add the recorded bass after selecting the written accompaniment.
            available.discard(30)

        def rank(s):
            n = bybar[m, s][0][9]
            score = next(
                (
                    value
                    for key, value in [
                        ("Violin I", 8),
                        ("Piano", 7),
                        ("Violoncello", 6),
                        ("Harp", 5),
                        ("Viola", 5),
                        ("Flute", 4),
                        ("Oboe", 4),
                    ]
                    if n.startswith(key)
                ),
                2,
            )
            if s in last:
                score += 6
            if any(lo <= m <= hi and s == st for lo, hi, st in wanted):
                score += 30
            if i == 6 and 22 <= m <= 35 and s in [25, 26]:
                score += 15
            return -score, s

        parts = []
        chosen = set()
        for s in sorted(available, key=rank):
            rows = bybar[m, s]
            if rows[0][9] in chosen:
                continue
            part = read_lane(rows, s, False, names)
            if not part["notes"]:
                continue
            if parts and [n[:4] for n in part["notes"]] == [n[:4] for n in parts[0]["notes"]]:
                continue
            part.update(doubling=[], cues=[])
            parts.append(part)
            chosen.add(rows[0][9])
            if len(parts) == 2:
                break
        if i != 2 or available != {30}:
            # A bass-only interlude must not displace the returning string voices.
            last = [p["staff"] for p in parts]
        if parts:
            f = next(v for a, v, _, _ in reversed(d.regions) if a <= m)
            result.append(
                dict(
                    m=m,
                    a=ticks(d, m, 0),
                    b=ticks(d, m, d.length[m - 1]),
                    len=d.length[m - 1],
                    fifths=f,
                    staff=parts[0]["staff"],
                    parts=parts,
                    back=True,
                    phrase=-((m - 1) // 4 + 1),
                )
            )
    return result


def reduce_bar(i, d, bar, allparts, names):
    # 以已听辨的主句为锚。每层只选一个实际谱表，复奏同一实音、同一节奏的乐器并列记名。
    m = bar["m"]
    first, layers, lower = settings[i, m]
    bar["fifths"] = next(f for a, f, _, _ in reversed(d.regions) if a <= m)
    bar["phrase"] = first
    bar["parts"] = []
    if not bar["notes"]:
        return
    available = {s: allparts[m, s] for s in range(1, len(d.names)) if allparts.get((m, s))}

    # 同一旋律即使有其他乐器叠奏，音符也只写一次。保留齐奏者以备查阅。
    def lane(s, bottom):
        return read_lane(available[s], s, bottom, names)

    def contour(part):
        return [(n[0], n[1], n[3]) for n in part["notes"]]

    lead = lane(bar["staff"], False)
    assert lead["notes"] == bar["notes"]
    parts = bar["parts"]
    parts.append(lead)
    for order, choices in enumerate(layers):
        for s in choices:
            if s not in available or any(p["staff"] == s for p in parts):
                continue
            extra = lane(s, order == len(layers) - 1)
            if any(contour(p) == contour(extra) for p in parts):
                continue
            parts.append(extra)
            break
    voices = parts[:]
    if lower is not None:
        below = lead["lower"] = lane(lower, False)
        assert lower not in [p["staff"] for p in parts]
        assert len(below["notes"]) == len(lead["notes"])
        for hi, lo in zip(lead["notes"], below["notes"]):
            assert hi[:2] == lo[:2] and hi[3] > lo[3] and hi[4:] == lo[4:]
        voices.insert(1, below)
    # 对比所有乐器的实际谱面音，按整小节比对同奏，避免把短暂相遇误写成全句齐奏。
    for part in voices:
        part["doubling"] = []
        for s, rows in available.items():
            if s == part["staff"]:
                continue
            if all(
                any(r[2] == t and r[3] == h and r[11] == mid for r in rows)
                for t, h, mid in contour(part)
            ):
                nm = short(rows[0][9], names)
                if nm != part["name"] and nm not in part["doubling"]:
                    part["doubling"].append(nm)
    if lower is not None:
        assert below["name"] == lead["name"] and below["doubling"] == lead["doubling"]
        bar["name"] = lead["caption"] = "＋".join([lead["name"], *lead["doubling"]])


entrances = []


def mark_entrances(i, pages, bybar):
    # 先看整曲，包含未选入缩谱的乐器。谱表全名区分各组，钢琴与竖琴的两手合并算休止。
    ends = defaultdict(dict)
    for rows in bybar.values():
        for r in rows:
            a, b = r[4:6]
            events = ends[r[9]]
            events[a] = max(events.get(a, b), b)
    gaps = {}
    for name, events in ends.items():
        last = None
        for a, b in sorted(events.items()):
            gaps[name, a] = None if last is None else max(0, a - last)
            last = max(last or b, b)
    previous = {}
    rhythms = {}
    end = None
    for bar in pages:
        m = bar["m"]
        beat = (bar["b"] - bar["a"]) * 480 / bar["len"]
        if end != bar["a"]:
            previous = {}
        current = {}
        for k, p in enumerate(bar["parts"]):
            s = p["staff"]
            name = bybar[m, s][0][9]
            part = (s, name)
            focus = part not in previous or (k == 0 and previous[part] != 0)
            current[part] = k
            # 连续小节同型的短奏算一个伴奏型，留出呼吸，不让乐器名每小节重进。
            pattern = [(n[0], n[1]) for n in p["notes"]]
            repeat = part in previous and rhythms.get(part) == pattern
            rhythms[part] = pattern
            marks = p["cues"] = []
            for j, n in enumerate(p["notes"]):
                at = n[5]
                gap = gaps[name, at]
                # 同一条线中的短气口不重触发。新入画时，半拍以内的断奏也视为延续。
                reveal = focus and j == 0
                if not reveal and repeat and not p.get("lower"):
                    continue
                if not n[4] & 1 and (
                    gap is None or gap >= max(250, beat * 0.5) and (reveal or gap >= max(950, beat * 2))
                ):
                    action = "enter"
                    reason = "首次发声" if gap is None else "休止后再入"
                elif reveal:
                    action = "rise"
                    reason = "转为主句" if part in previous else "延续声部入画"
                else:
                    continue
                marks.append([at, action])
                entrances.append(
                    [i, m, n[0], at, s, p["name"], "进入" if action == "enter" else "浮出", reason, gap]
                )
        previous = current
        end = bar["b"]


names = dict(
    zip(
        "Piccolo Trumpet Flugelhorn Horn Trombone Tuba Bassoon Oboe Clarinet Flute Piano Harp Viola Violoncello Contrabass Glockenspiel Vibraphone Xylophone Timpani Chimes".split(),
        "短笛 小号 柔音号 圆号 长号 大号 巴松 双簧管 单簧管 长笛 钢琴 竖琴 中提琴 大提琴 低音提琴 钟琴 颤音琴 木琴 定音鼓 管钟".split(),
    )
)
names.update(
    {
        "Violin": "小提琴",
        "Electric Guitar": "电吉他",
        "English Horn": "英国管",
        "Tubular Bells": "管钟",
        "Bass Trombone": "低音长号",
        "Bass Clarinet": "低音单簧管",
        "Piccolo Trumpet": "高音小号",
    }
)


def orchestration(i, d, singing):
    # 复听后分乐句定谱表。遇休止只在同一句指定的应答谱表中找替代。
    bybar = defaultdict(list)
    for r in instruments:
        if r[0] == i:
            bybar[r[1], r[6]].append(r)
    seg = []
    pages = []
    for row in config("器乐选句"):
        if int(row["曲号"]) != i:
            continue
        first, last = int(row["首小节"]), int(row["末小节"])
        staves = list(map(int, row["谱表顺序"].split(",")))
        for m in range(first, last + 1):
            if d.tim[m - 1][0] is None:
                continue
            a, b = ticks(d, m, 0), ticks(d, m, d.length[m - 1])
            ns = []
            staff = 0
            voice = 0
            if staves == [0]:
                name = row["听辨"]
            else:
                staff = next((s for s in staves if bybar[m, s]), None)
                if staff is None:
                    continue
                src = bybar[m, staff]
                voice = min(z[7] for z in src)
                lane = sorted((z for z in src if z[7] == voice), key=lambda z: (z[2], -z[11]))
                # 取实际谱表同一声部的上方音，保留原有拼写、连线、拍点和时值。
                lastEnd = 0
                for r in lane:
                    t, h = r[2:4]
                    if t < lastEnd - 1:
                        continue
                    ns.append([t, h, r[10], r[11], r[13], r[4], r[5]])
                    lastEnd = t + h
                    leads.append([i, m, t, h, r[4], r[5], staff, voice, r[9], r[10], r[11], r[13]])
                part = lane[0][9]
                name = next(
                    (names[n] for n in sorted(names, key=len, reverse=True) if part.startswith(n)), part
                )
            page = dict(
                m=m, a=a, b=b, len=d.length[m - 1], name=name, staff=staff, voice=voice, notes=ns
            )
            reduce_bar(i, d, page, bybar, names)
            name = page["name"]
            if seg and seg[-1][2] == name and a == seg[-1][1]:
                seg[-1][1] = b
            else:
                seg.append([a, b, name])
            pages.append(page)
    accompaniment = background(i, d, pages, bybar, names)
    # Keep the written low lines separate when the album also supplies a bass cue.
    written = {k: v for k, v in bybar.items() if k[1] != 30} if i == 2 else bybar
    support(pages + accompaniment, singing, written, read_lane, names)
    if i == 2:
        highway.restore(pages + accompaniment, bybar, config("绝交配器"), read_lane, names)
    mark_entrances(i, pages, bybar)
    # Export the same parts that feed the player, including both hands and lower voices.
    for bar in sorted(pages + accompaniment, key=lambda b: b["m"]):
        for k, part in enumerate(bar["parts"]):
            level = "伴奏" if bar.get("back") else "合奏" if k else "主句"
            if part.get("bass"):
                level = "唱段低音"
            for line in [part, *([part["lower"]] if "lower" in part else [])]:
                for t, h, spelling, mid, tie, start, stop in line["notes"]:
                    reduced.append(
                        [
                            i,
                            bar["m"],
                            bar["fifths"],
                            t,
                            h,
                            start,
                            stop,
                            line["staff"],
                            line["voice"],
                            line["name"],
                            spelling,
                            mid,
                            tie,
                            level if line is part else "合奏",
                            "、".join(line["doubling"]),
                        ]
                    )
    cues.extend([[i, *r] for r in seg])
    return dict(
        orchestra=seg,
        staffMusic=pages,
        solos=solo_track(i),
        snare=snare_track(i, d, extra[i - 1]),
        backing=accompaniment,
    )


leads = []
for i in SONGS:
    d = Obj(**metadata[i - 1])
    path = ROOT / "成品" / d.file
    if options.variants and i == 3:
        path = ROOT / "转录工程/校对/器乐补录_20261215" / (path.stem + "_据原录音补录.mscz")
        d.names.append("A. Sax.")
        d.grp.append("木管")
    if not path.is_file():
        raise SystemExit(f"Missing {path.relative_to(ROOT)}")
    d.sha = hashlib.sha256(path.read_bytes()).hexdigest()
    d.notes = extract(path, d.length)
    if i == 2:
        highway.add_cues(d, ROOT)
    print(d.file, len(d.notes), "native notes")
    d.regions = regions[i]
    d.grid = d.tim
    d.tim = [r.copy() for r in d.tim]
    for (song, m), row in retime.items():
        if song != i:
            continue
        a, b = [int(row[x]) / 1000 for x in ("起ms", "止ms")]
        assert a < b
        d.tim[m - 1][:2] = [a, b]
        d.tim[m - 1][3] = "局部校时 · " + row["说明"]
    for k in range(1, len(d.tim)):
        if (i, k) in retime or (i, k + 1) in retime:
            if d.tim[k - 1][1] != None and d.tim[k][0] != None:
                assert d.tim[k - 1][1] <= d.tim[k][0]
    d.vo = [s for s, x in enumerate(d.grp) if x == "人声"]
    d.who = dict(zip(d.vo, roles[i]))
    for m, (a, b, sec, flag) in enumerate(d.tim, 1):
        bars.append(
            [
                i,
                m,
                d.length[m - 1],
                None if a is None else round(1000 * a),
                None if b is None else round(1000 * b),
                sec,
                flag,
            ]
        )
    vs = build_notes(i, d, extra[i - 1])
    for s, tr in vs.items():
        assert all(a.end_ms <= b.start_ms for a, b in zip(tr, tr[1:])), [
            (a, b) for a, b in zip(tr, tr[1:]) if a.end_ms > b.start_ms
        ]
    lines = sorted(
        chain.from_iterable(phrases(i, s, tr) for s, tr in vs.items()), key=lambda x: x.start_ms
    )
    notes = {e.id: e for e in sorted(chain.from_iterable(vs.values()), key=lambda x: x.start_ms)}
    assert len(notes) == sum(map(len, vs.values()))
    block = pairs(i, vs)
    ass(i, d, vs, lines, notes)
    for e in notes.values():
        events.append(
            [
                i,
                e.role,
                e.bar,
                e.tick,
                e.duration,
                e.start_ms,
                e.end_ms,
                e.pitch,
                e.midi,
                e.hz,
                e.score,
                e.unit,
                e.sung,
                e.alternative,
                e.tie,
                e.timing,
                e.grid_start_ms,
                e.grid_end_ms,
                e.phrase,
                e.id,
                e.tonic,
                e.degree,
                e.octave,
                e.solfa,
            ]
        )
    for l in lines:
        textrows.append(
            [i, l.role, l.first_bar, l.last_bar, l.start_ms, l.end_ms, l.text, l.alternative, l.id]
        )
    ks = []
    for m, f, center, why in d.regions:
        sig = next(s for start, s in reversed(d.keys) if start <= m)
        key, n = move_key(f)
        ks.append([m, sig, key, n, center, why])
        keydata.append(
            [i, m, ticks(d, m, 0) if d.tim[m - 1][0] != None else None, sig, key, n, center, why]
        )
    for l in lines:
        a = [notes[x] for x in l.notes]
        tokens = []
        for j, e in enumerate(a):
            token = (
                (e.degree + ("↑" * e.octave if e.octave > 0 else "↓" * (-e.octave))) if e.degree else "×"
            )
            if e.tie & 1 and not e.unit:
                token = "–"
            if j and a[j - 1].tonic != e.tonic:
                token = "[1=" + e.tonic + "]" + token
            tokens.append(token)
        tunes.append(
            [
                i,
                l.id,
                l.role,
                l.first_bar,
                l.last_bar,
                l.start_ms,
                l.end_ms,
                a[0].tonic,
                l.text,
                " ".join(tokens),
                " ".join(e.unit or "–" for e in a),
            ]
        )
    pack = dict(
        id=i,
        barLengths=d.length,
        **orchestration(i, d, {e.bar for e in notes.values() if e.midi is not None}),
        title=titles[i],
        keys=ks,
        signatures=d.keys,
        duration_ms=d.duration_ms,
        score=d.file,
        sha256=d.sha,
        roles=d.who,
        colors={nm: palette[nm] for nm in d.who.values()},
        phrases=list(map(vars, lines)),
        notes=list(map(vars, notes.values())),
        harmony=block,
    )
    write(dest / f"{i:02}.json", pack)
    packs.append(pack)
    print(
        i,
        len(set(e.bar for e in notes.values())),
        len(lines),
        len(notes),
        len(block),
        Counter(e.timing for e in notes.values()),
    )
assert not edits and not link, (edits, link)
assert not stroke
table("小军鼓", "曲号 谱表 小节 起tick 长tick 起ms 止ms 前倚音数 滚奏细分 重音", drumRows)
table(
    "乐器进入",
    "曲号 小节 起tick 起ms 谱表 乐器 动画 依据 之前休止ms",
    sorted(entrances, key=lambda r: (r[0], r[3], r[4])),
)
table(
    "器乐缩谱",
    "曲号 小节 调号升降数 起tick 长tick 起ms 止ms 谱表 声部 乐器 实音 MIDI 连线 层次 同奏",
    reduced,
)
table("器乐旋律", "曲号 小节 起tick 长tick 起ms 止ms 谱表 声部 乐器 实音 MIDI 连线", leads)
table("器乐提示", "曲号 起ms 止ms 乐器", cues)
table(
    "逐字提示",
    "曲号 角色 句ID 音ID 提示字 起ms 止ms 类型 前置空格数 代表色",
    sorted(articulation, key=lambda r: (r[0], r[5], r[3])),
)
table("调号与首调", "曲号 起始小节 起ms 原调号升降数 无点1 参考MIDI 调性中心 和声依据", keydata)
table("首调分句", "曲号 句ID 角色 首小节 末小节 起ms 止ms 无点1 显示词 逐音首调 逐音唱词", tunes)
table("小节", "曲号 小节 总tick 起ms 止ms 谱秒数 原定位说明", bars)
table("分句", "曲号 角色 首小节 末小节 起ms 止ms 显示词 待听备选 句ID", textrows)
table(
    "人声逐音",
    "曲号 角色 小节 起tick 长tick 起ms 止ms 实音 MIDI Hz 谱面字 新字 所唱字 待听备选 连线 计时 原起ms 原止ms 句ID 音ID 无点1 首调级数 相对八度 唱名",
    events,
)
table(
    "双人和声",
    "曲号 起ms 止ms 甲小节 乙小节 甲 甲唱字 甲实音 甲MIDI 乙 乙唱字 乙实音 乙MIDI 高声部 低声部 音程 半音数 甲音ID 乙音ID 甲无点1 甲级数 甲八度 乙无点1 乙级数 乙八度",
    duo,
)
table(
    "器乐实音",
    "曲号 小节 起tick 长tick 起ms 止ms 谱表 声部 乐组 乐器 实音 MIDI Hz 连线",
    sorted(instruments, key=lambda x: (x[0], x[4], x[6], x[7], x[11])),
)
print(
    len(events), "人声音符", len(textrows), "字幕行", len(duo), "重唱片段", len(instruments), "器乐实音"
)
for p in packs:
    p["bars"] = [row[1:2] + row[3:5] for row in bars if row[0] == p["id"] and row[3] is not None]
# 只为页面补充同一音型的上下八度加倍。每个音的拍位、时值和移位都须匹配，排除已单列的乐器。
sounding = defaultdict(lambda: defaultdict(set))
for i, m, t, h, _, _, staff, _, _, part, _, mid, *_ in instruments:
    sounding[i, m][staff, part].add((t, h, mid))
for pack in packs:
    for bar in pack["staffMusic"]:
        selected = {p["staff"] for p in bar["parts"]}
        for p in bar["parts"]:
            if len(p["notes"]) < 3 or p.get("lower"):
                continue
            extra = []
            for (staff, part), tones in sounding[pack["id"], bar["m"]].items():
                if staff in selected:
                    continue
                partner = short(part, names)
                if partner == p["name"] or partner in p["doubling"]:
                    continue
                for shift in [-12, 12, -24, 24]:
                    if all((n[0], n[1], n[3] + shift) in tones for n in p["notes"]):
                        extra.append([partner, shift // 12])
                        break
            if extra:
                p["octaves"] = extra
del sounding
# 原有 JSON、字幕、独立时间轴保持原始定位，额外的器乐播放校时随页面内嵌。
for p in packs:
    clock = [
        [int(r["谱面ms"]), int(r["录音ms"])] for r in config("器乐跟谱校时") if int(r["曲号"]) == p["id"]
    ]
    p["staffClock"] = [[0, 0], *clock, [p["duration_ms"], p["duration_ms"]]]
    assert all(a < c and b < d for (a, b), (c, d) in zip(p["staffClock"], p["staffClock"][1:]))

for pack, meta in zip(packs, metadata):
    pack["starts"] = meta["starts"]
    write_source(out / filename(pack["id"]), project(pack))
# Reuse this checkout's runtime and audio without copying any source files to docs.
preview = [render(read(out / filename(i))) for i in SONGS]
prefix = "../" * len(root.relative_to(ROOT).parts) + "docs/"
for d in preview:
    d["audio"] = prefix + d["audio"].removeprefix("./")
(root / "songs.js").write_text("const data=" + compact(preview) + ";\n", encoding="utf-8")
html = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
html = html.replace("./assets/songs.js", "./songs.js").replace("./assets/", prefix + "assets/")
(root / "index.html").write_text(html, encoding="utf-8")
print(f"Review {out.relative_to(ROOT)} against scores. No public files were changed.")
