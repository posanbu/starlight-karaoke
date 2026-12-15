from data import *
from collections import Counter

for i in range(1, 7):
    d = data(i)
    instruments = rows("器乐实音", i)
    v = sorted(
        [n for n in d["notes"] if n["midi"] != None], key=lambda n: n["start_ms"]
    )
    end = 0
    raw = np.load(X / f"scan{i}.npz")
    h = raw["h"]
    s = raw["score"]
    tv = raw["t"]
    ts = times(i)
    for n in v:
        t = n["start_ms"]
        gap = t - end
        end = max(n["end_ms"], end)
        if gap < 3100:
            continue
        sel = [
            e
            for e in instruments
            if e["起ms"]
            and t - 3280 < int(e["起ms"]) < t - 510
            and int(e["止ms"]) - int(e["起ms"]) >= 155
        ]
        sam = {}
        for e in sel:
            m = int(e["MIDI"])
            p = m - 42
            if p < 0 or p >= 55:
                continue
            a, b = map(int, (e["起ms"], e["止ms"]))
            sl = (tv >= (a - 75) / 1000) & (tv < min(b, a + 450) / 1000)
            f = h[sl, 0, :]
            if not len(f):
                continue
            strength = np.mean(f[:, p] / (f.max(1) + 0.001))
            rel = np.median(f[:, p])
            if rel < 2:
                continue
            rank = strength * min(1, (t - a) / 1200) * min(1, rel / 7)
            sam[(a, m)] = (
                rank,
                str(e["实音"])
                + "@"
                + str(a)
                + "#"
                + e["谱表"]
                + ":"
                + str(round(100 * strength)),
            )
        z = " ".join(x for y, x in sorted(sam.values(), reverse=True)[:4])
        sl = (tv >= (t - 1800) / 1000) & (tv < t / 1000)
        lead = Counter((np.argmax(h[sl, 0], 1) + 42)).most_common(3)
        print(
            f"{i}.{n['bar']} {t} {n['pitch']} "
            + " ".join(pitch(p) for p, c in lead)
            + " | "
            + z
        )
