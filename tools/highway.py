"""Recording cues and supplemental orchestral layers for わがままハイウェイ."""

from native import extract


def add_cues(d, root):
    # Read the five edited cells only. Keep every other edit in the main MSCZ.
    src = (
        root / "转录工程/校对/绝交配器_20261215/02_wagamama-highway_钢琴低音鼓组补录.mscz"
    )
    selected = {(30, 77), (30, 85), (20, 94), (20, 95), (31, 115)}
    if len(d.names) != 30 or any(r[0] >= 30 for r in d.notes):
        raise ValueError("Update the staff map before importing the extra bass part")
    if any(r[10] and r[9] != "slash" for r in d.notes if tuple(r[:2]) in selected):
        raise ValueError(
            "Main score now contains piano notes in mm.94–95. Review the recording cues."
        )
    d.names.extend(["Bass", "Drums"])
    d.grp.extend(["弦乐", "打击"])
    d.notes = [r for r in d.notes if tuple(r[:2]) not in selected]
    d.notes.extend(r for r in extract(src, d.length) if tuple(r[:2]) in selected)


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
