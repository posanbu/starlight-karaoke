from scoremap import *
from collections import defaultdict
import sys

i, start, end = map(int, sys.argv[1:4])
sel = map(int, sys.argv[4:])
sel = set(sel)
r = rows("器乐实音", i)
s = get(i)
ts = times(i)
for b in range(start, end + 1):
    blocks = defaultdict(list)
    for e in r:
        sid = int(e["谱表"])
        if int(e["小节"]) == b and (not sel or sid in sel):
            blocks[sid].append(e["实音"])
    print(
        b,
        ts[b],
        " ".join(
            str(k) + ":" + ",".join(dict.fromkeys(v))[:24]
            for k, v in sorted(blocks.items())
        ),
    )
