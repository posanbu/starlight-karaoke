"""Recording cues and supplemental orchestral layers for わがままハイウェイ."""

from native import extract


import csv
from collections import defaultdict


def add_cues(d, root):
    # Only the transcribed staff/bar pairs override the original six native scores.
    folder = root / "转录工程/校对/绝交即兴_20261215"
    src = folder / "02_wagamama-highway_连续即兴.mscz"
    with (folder / "录音起音.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    selected = {(int(r["谱表"]), int(r["原小节"])) for r in rows} | {(31, 115)}
    if len(d.names) != 30 or any(r[0] >= 30 for r in d.notes):
        raise ValueError("Update the Highway staff map first")
    if any(r[10] and r[9] != "slash" for r in d.notes if tuple(r[:2]) in selected):
        raise ValueError("Review the newly written main score before applying improvised passages")
    d.names.extend(["Bass", "Drums"])
    d.grp.extend(["弦乐", "打击"])
    d.notes = [r for r in d.notes if tuple(r[:2]) not in selected]
    d.notes.extend(r for r in extract(src, d.length) if tuple(r[:2]) in selected)
    # Convert measured audio onsets back into the existing staff clock. A rest or
    # tied continuation retains its metrical position between neighboring attacks.
    with (root / "config/器乐跟谱校时.csv").open(encoding="utf-8-sig") as f:
        clock = [
            (int(r["谱面ms"]), int(r["录音ms"])) for r in csv.DictReader(f) if r["曲号"] == "2"
        ]
    d.cueTime = defaultdict(dict)
    for r in rows:
        st, m, t, h, at = (int(r[k]) for k in ("谱表", "原小节", "起tick", "长tick", "原轨ms"))
        if h == 0:
            continue
        for (a, b), (x, y) in zip(clock, clock[1:]):
            if b <= at <= y:
                d.cueTime[st, m][t] = round(a + (at - b) * (x - a) / (y - b))
                break
        else:
            raise ValueError((m, at))


def synced(d, st, m, t, h, grid):
    events = d.cueTime.get((st, m))
    if not events:
        return grid(d, m, t), grid(d, m, t + h)
    ticks = sorted(
        {0: grid(d, m, 0), d.length[m - 1]: grid(d, m, d.length[m - 1]), **events}.items()
    )

    def time(pos):
        for (a, b), (c, e) in zip(ticks, ticks[1:]):
            if a <= pos <= c:
                assert b < e, (m, st, events, b, e)
                return round(b + (e - b) * (pos - a) / (c - a))
        raise ValueError(pos)

    return time(t), time(t + h)


def restore(bars, sources, config, read_lane, names):
    plan = {m: r for r in config for m in range(int(r["首小节"]), int(r["末小节"]) + 1)}
    for bar in bars:
        m = bar["m"]
        if m not in plan:
            continue
        row = plan[m]
        remove = {int(n) for n in row["让位谱表"].split("/") if n}
        parts = bar["parts"]
        assert not parts or parts[0]["staff"] not in remove
        parts[:] = [p for p in parts if p["staff"] not in remove]
        for token in row["增加谱表"].split("/"):
            st = int(token)
            if not sources.get((m, st)) or any(p["staff"] == st for p in parts):
                continue
            lane = read_lane(sources[m, st], st, st in (11, 12, 29), names)
            # A distinct timbre can share a head. Remove a redundant unison label.
            for part in parts:
                if lane["name"] in part["doubling"]:
                    part["doubling"].remove(lane["name"])
            lane.update(doubling=[], cues=[])
            parts.append(lane)
        assert len(parts) <= 5, (m, len(parts))
