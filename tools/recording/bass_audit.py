"""Compare signed-off production data, native notation, current reduction and album."""

from collections import Counter, defaultdict
import csv
import json
import sys

import numpy as np
from scipy import fft
from scoremap import audio
from source import K, P, X, path

sys.path.insert(0, str(P / "tools"))
from bass import LIMIT
from native import extract
from score import filename, midi, read, render

OUT = X / "低声部"
SR = 4000
STEP = 160  # 40 ms
WINDOW = 1200
NFFT = 8192


def scan(i):
    """Strongest low peak and level in the mix. Neither identifies an instrument."""
    signal = audio(i, sr=SR)
    frames = np.lib.stride_tricks.sliding_window_view(
        np.pad(signal, WINDOW // 2), WINDOW
    )[::STEP]
    hz = fft.rfftfreq(NFFT, 1 / SR)
    bins = np.flatnonzero((hz >= 29) & (hz <= 170))
    win = np.hanning(WINDOW).astype(np.float32)
    peaks, levels, contrast = [], [], []
    for a in range(0, len(frames), 256):
        mag = abs(fft.rfft(frames[a : a + 256] * win, NFFT)) * (2 / win.sum())
        low = mag[:, bins]
        pick = np.argmax(low, axis=1)
        peaks.extend(hz[bins[pick]])
        level = low.max(axis=1)
        levels.extend(20 * np.log10(level + 1e-9))
        contrast.extend(20 * np.log10((level + 1e-9) / (np.median(low, axis=1) + 1e-9)))
    return (
        np.arange(len(frames)) * STEP * 1000 / SR,
        np.array(peaks),
        np.array(levels),
        np.array(contrast),
    )


def dump(name, header, rows):
    with (OUT / (name + ".csv")).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def ranges(values):
    out = []
    for m in sorted(set(values)):
        if not out or m > out[-1][-1] + 1:
            out.append([])
        out[-1].append(m)
    return (
        "、".join(str(g[0]) if len(g) == 1 else f"{g[0]}–{g[-1]}" for g in out) or "—"
    )


def parts(song):
    return {b["m"]: b["parts"] for b in song["backing"] + song["staffMusic"]}


def lowest(lines):
    tones = [
        (n[3], n[2])
        for p in lines
        for line in [p, p.get("lower", {})]
        for n in line.get("notes", [])
    ]
    return min(tones, default=(200, ""))


def audit(i):
    song = render(read(P / "scores" / filename(i)))
    old = parts(read(K / "时间轴" / f"0{i}.json"))
    new = parts(song)
    voices = {n["bar"] for n in song["notes"] if n["midi"] is not None}
    times = {m: (a, b) for m, a, b in song["bars"]}
    src, dst = zip(*song["staffClock"])

    def clock(t):
        return int(round(np.interp(t, src, dst)))

    native = set()
    slash = defaultdict(set)
    for st, m, t, h, p, _, v, tie, _, head, play in extract(
        path(i), song["barLengths"]
    ):
        if head == "slash":
            slash[m].add(st)
        if play and h and head not in ("cross", "slash"):
            native.add((m, st, v + 1, t, h, p, tie))
    inst = defaultdict(list)
    with (P / "build/timeline/器乐实音.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if int(r["曲号"]) == i and not (i == 2 and int(r["谱表"]) == 30):
                inst[int(r["小节"])].append(r)
    recorded = {}
    if i == 2:
        with (P / "config/绝交即兴.csv").open(encoding="utf8") as f:
            recorded = {int(r["小节"]): r["说明"] for r in csv.DictReader(f) if r["谱表"]=="30"}
    ts, freq, level, contrast = scan(i)
    # Audition decisions are deliberately separate from spectral detection.
    decisions = {}
    with (P / "转录工程/校对/唱段低音_20261215/复听判定.csv").open(
        encoding="utf-8-sig"
    ) as f:
        for row in csv.DictReader(f):
            if int(row["曲号"]) == i:
                for bar in range(int(row["首小节"]), int(row["末小节"]) + 1):
                    decisions[bar] = row["复听意见"]
    groups = defaultdict(list)
    vocals = {n["id"]: n for n in song["notes"]}
    unison = 0
    for row in song["harmony"]:
        x, y = sorted([vocals[row[k]] for k in ("a", "b")], key=lambda n: n["midi"])
        if x["midi"] == y["midi"]:
            unison += 1
            continue
        harmonies.append(
            [
                i,
                x["bar"],
                y["bar"],
                row["start_ms"],
                row["end_ms"],
                x["role"],
                x["pitch"],
                y["role"],
                y["pitch"],
                row["interval"],
                x["id"],
                y["id"],
            ]
        )
    for m in sorted(voices):
        a, b = map(clock, times[m])
        before, after = lowest(old.get(m, [])), lowest(new.get(m, []))
        section = inst[m]
        low = [r for r in section if r["乐组"] != "打击" and int(r["MIDI"]) <= LIMIT]
        added = [p for p in new.get(m, []) if p.get("bass")]
        if low and after[0] > LIMIT:
            raise ValueError((i, m, "Missing written low line"))
        if m in recorded and not low:
            outcome = "据录音补入贝斯"
        elif added:
            outcome = "恢复低音区" if before[0] > LIMIT else "补入独立低声部"
        elif low:
            outcome = "原缩谱已有"
        elif any(int(r["MIDI"]) <= LIMIT for r in section):
            outcome = "仅打击在低音区"
        elif not section:
            outcome = "无定音伴奏"
        else:
            outcome = "仅中高音伴奏"
        idx = (a + 80 <= ts) & (ts < b - 80)
        strong = idx & (level >= -38) & (contrast >= 12)
        peak = Counter(np.rint(69 + 12 * np.log2(freq[strong] / 440)).astype(int))
        common = peak.most_common(1)
        hz = ""
        if common and common[0][1] >= 5:
            center = 440 * 2 ** ((common[0][0] - 69) / 12)
            hz = round(
                float(
                    np.median(freq[strong & (abs(12 * np.log2(freq / center)) <= 0.5)])
                ),
                1,
            )
        note = ""
        if m in recorded:
            assert any(p['staff'] == 30 for p in new[m]), m
            note = '连续贝斯见绝交即兴起音表。' + recorded[m]
            if recorded[m] and '待核' in recorded[m]:
                groups["贝斯细节待核"].append(m)
        elif not low and m in decisions:
            note = decisions[m]
            groups["复听保留空白"].append(m)
        elif not low:
            note = "待听，混音有低频峰" if hz else "待听，未检出稳定低峰"
            groups["待听"].append(m)
        groups[outcome].append(m)
        activities.append(
            [
                i,
                m,
                a,
                b,
                outcome,
                before[1],
                after[1],
                ",".join(str(x) for x in sorted(slash[m])),
                ",".join(p["name"] for p in added),
                hz,
                round(float(level[idx].max()), 1) if idx.any() else "",
                note,
            ]
        )
        for part in added:
            staff = part["staff"]
            for t, h, spelling, p, tie, on, off in part["notes"]:
                assert (m, staff, part["voice"], t, h, p, tie) in native
                assert midi(spelling) == p
                start, stop = clock(on), clock(off)
                mask = (ts >= start) & (ts < stop)
                expected = 440 * 2 ** ((p - 69) / 12)
                match = (
                    mask
                    & (level >= -38)
                    & (contrast >= 12)
                    & (abs(12 * np.log2(freq / expected)) < 0.5)
                )
                measured = (
                    round(float(np.median(freq[match])), 1) if match.any() else ""
                )
                events.append(
                    [
                        i,
                        m,
                        staff,
                        part["voice"],
                        part["name"],
                        t,
                        h,
                        tie,
                        spelling,
                        p,
                        start,
                        stop,
                        round(expected, 1),
                        measured,
                        int(match.sum()),
                        int(mask.sum()),
                    ]
                )
    print(
        i,
        len(voices),
        "bars",
        len([r for r in harmonies if r[0] == i]),
        "harmony",
        unison,
        "unison",
    )
    for name, L in groups.items():
        print(name, len(L), ranges(L))
        summaries.append([i, name, len(L), ranges(L)])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    activities, events, harmonies, summaries = [], [], [], []
    for i in range(1, 7):
        audit(i)
    dump("逐曲小节", "曲号 类别 小节数 小节范围", summaries)
    dump(
        "唱段对照",
        "曲号 小节 录音起ms 录音止ms 处理 旧缩谱最低音 新缩谱最低音 斜线谱表 新增谱表乐器 低频众数Hz 最强低峰dBFS 复核",
        activities,
    )
    dump(
        "低音逐音",
        "曲号 小节 谱表 声部 乐器 起tick 长tick 连线 实音 MIDI 录音起ms 录音止ms 理论Hz 峰值中位Hz 同音峰帧数 总帧数",
        events,
    )
    dump(
        "低人声",
        "曲号 下方小节 上方小节 录音起ms 录音止ms 下方角色 下方实音 上方角色 上方实音 音程 下方音ID 上方音ID",
        harmonies,
    )
