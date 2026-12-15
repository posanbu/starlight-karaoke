from scoremap import *
import json


def data(i):
    return json.load((K / "时间轴" / f"0{i}.json").open())


if __name__ == "__main__":
    d = data(6)
    print(list(d), d["notes"][0], d["phrases"][0], d["keys"][:2])
    for i in range(1, 7):
        d = data(i)
        v = sorted(
            [n for n in d["notes"] if n["midi"] != None], key=lambda n: n["start_ms"]
        )
        end = -9999
        print("entrances", i)
        for n in v:
            t = n["start_ms"]
            gap = t - end
            if gap > 3600:
                print(
                    "%s@%s: %s (%s) %s"
                    % (n["bar"], t, n["pitch"], n["degree"], round(gap / 1000, 1)),
                    end=" | ",
                )
            end = max(n["end_ms"], end)
        print()
        for q in d["keys"][1:]:
            before = [n for n in v if n["bar"] < q[0]]
            after = [n for n in v if n["bar"] >= q[0]]
            b = before[-1] if before else None
            a = after[0] if after else None
            if not a:
                continue
            print(q[0], q[2], q[1], b and b["end_ms"], a["start_ms"], a["bar"])
