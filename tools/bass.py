"""Retain an actual low instrumental line under vocal phrases."""

from collections import defaultdict

# A search bound for accompaniment, never a pitch to transpose or synthesize.
LIMIT = 52  # E3, concert pitch


def support(bars, singing, bybar, read_lane, names):
    """Add one complete source voice. Don't make a new line from unrelated minima."""
    sources = defaultdict(lambda: defaultdict(list))
    for (m, staff), rows in bybar.items():
        for r in rows:
            if r[8] != "打击":
                sources[m][staff, r[7]].append(r)
    previous = None
    for bar in sorted(bars, key=lambda b: b["m"]):
        m, parts = bar["m"], bar["parts"]
        if m not in singing or not parts:
            previous = None
            continue
        options = []
        for (staff, voice), rows in sources[m].items():
            if min(r[11] for r in rows) > LIMIT:
                continue
            lane = read_lane(rows, staff, True, names)
            played = lane["notes"]
            beats = sum(n[1] for n in played if n[3] <= LIMIT)
            # Weight duration and register. Prefer a continuing line at a tie or a handoff.
            depth = sum(n[1] * max(0, LIMIT + 1 - n[3]) for n in played)
            value = (beats + depth / 14) / bar["len"]
            if rows[0][9] == "Contrabass":
                value += 0.25
            if previous and previous[0] == m - 1 and previous[1:3] == (staff, voice):
                value += 0.20
                head, tail = played[0], previous[3]
                if head[4] & 1 and tail[4] & 2 and head[3] == tail[3]:
                    value += 4
            options.append((value, lane))
        previous = None
        for _, lane in sorted(options, key=lambda x: -x[0]):
            staff = lane["staff"]
            same = next((p for p in parts if p["staff"] == staff), None)
            if any(p["notes"] == lane["notes"] for p in parts):
                previous = m, staff, lane["voice"], lane["notes"][-1]
                break
            if same is not None:
                continue  # Preserve the lead and any explicitly paired line.
            if len(parts) >= 4:
                if any(n[3] <= LIMIT for p in parts for n in p["notes"]):
                    break  # An existing bass part already anchors this dense texture.
            lane.update(doubling=[], cues=[], bass=True)
            parts.append(lane)
            previous = m, staff, lane["voice"], lane["notes"][-1]
            break
