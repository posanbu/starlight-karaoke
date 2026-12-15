"""Audit actual brass staves against both reductions, including bars without brass."""

from collections import defaultdict
import csv
import json
import sys
from source import K, P, X

sys.path.insert(0, str(P / "tools"))
from score import filename, read, render
from native import extract

song = render(read(P / "scores" / filename(2)))
prior = read(K / "时间轴/02.json")
staves = set(range(6, 13))


def bars(s):
    return {b["m"]: b["parts"] for b in s["staffMusic"] + s["backing"]}


def labels(group):
    return " / ".join(str(p["staff"]) + " " + p["name"] for p in group)


def clock(t):
    for (a, b), (x, y) in zip(song["staffClock"], song["staffClock"][1:]):
        if a <= t <= x:
            return round(b + (y - b) * (t - a) / (x - a))
    raise ValueError(t)


def stamp(t):
    return f"{t//60000:02d}:{t/1000%60:06.3f}"


before, now = bars(prior), bars(song)
native = defaultdict(set)
for staff, m, t, h, p, l, v, tie, tpc, head, play in extract(
    P / "成品" / filename(2).replace(".json", ".mscz"), song["barLengths"]
):
    if staff in staves and h and play and head not in ("cross", "slash"):
        native[m].add((staff, t, h, p, tie))
out = X / "绝交配器"
out.mkdir(exist_ok=True)
total = covered = 0
with (out / "铜管逐小节.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        "小节 原轨起 原轨止 总谱铜管谱表 旧缩谱直列 新缩谱直列 逐音未展开谱表 新缩谱全体".split()
    )
    for m, a, b in song["bars"]:
        original = {r[0] for r in native[m]}
        first = [p for p in before.get(m, []) if p["staff"] in staves]
        last = [p for p in now.get(m, []) if p["staff"] in staves]
        if original:
            total += 1
            covered += bool(first)
            assert last, (m, "no direct brass line")
        played = {
            (p["staff"], n[0], n[1], n[3], n[4]) for p in last for n in p["notes"]
        }
        assert played <= native[m], m
        omitted = {r[0] for r in native[m] - played}
        w.writerow(
            [
                m,
                stamp(clock(a)),
                stamp(clock(b)),
                ",".join(map(str, sorted(original))),
                labels(first),
                labels(last),
                ",".join(map(str, sorted(omitted))),
                labels(now.get(m, [])),
            ]
        )
print("Brass bars", total, "previously explicit", covered, "restored", total - covered)
