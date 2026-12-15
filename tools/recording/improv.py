"""Write the recording passages to a new native edition and an onset ledger."""

import csv, re, sys, zipfile
from xml.etree import ElementTree as E
from add import add, note, label
from source import P, X, bar

sys.path.insert(0, str(P / "tools"))
from native import voice_events

review = P / "转录工程/校对"
before = next((review / "绝交配器_20261215").glob("02*.mscz"))
out = X / "绝交即兴"
out.mkdir(exist_ok=True)
combined = "02_wagamama-highway_连续即兴.mscz"
title = "据原录音补录 · わがままハイウェイ"
names = {20: "钢琴 · 主线及部分叠音", 30: "Bass · 实音低八度", 31: "鼓组 · 仅记突出节奏，鼓件待核"}
markers = {
    69: "F · mm.69–76 · 02:25.21–02:43.41",
    77: "G · mm.77–93 · 02:43.41–03:24.46",
    133: "N · mm.133–140 · 04:47.82–05:03.04",
    94: "H · mm.94–101 · 03:24.46–03:43.88",
}


def rows():
    with (P / "config/绝交即兴.csv").open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def write_beat(v, seq):
    for word in seq.split():
        if word[0] in "([":
            triplet = word[0] == "("
            t = add(v, "Tuplet")
            add(t, "normalNotes", 2 if triplet else 4)
            add(t, "actualNotes", 3 if triplet else 6)
            add(t, "baseNote", "eighth" if triplet else "16th")
            n = add(t, "Number")
            add(n, "style", "tuplet")
            add(n, "text", "3" if triplet else "6")
            word = word[1:]
        tie = word.startswith("~")
        if tie:
            word = word[1:]
        token = re.fullmatch(r"(-|[0-9+]+)([qsehwz]\.?)[])]?", word)
        if not token:
            raise ValueError(word)
        num, typ = token.groups()
        pitches = None if num == "-" else list(map(int, num.split("+")))
        e = note(v, pitches, typ)
        if tie:
            events = list(voice_events(v))
            pos = [(c, t) for c, t in events if c is not None and c.tag == "Chord"]
            (prev, t), (cur, u) = pos[-2:]
            assert prev.findtext("Note/pitch") == cur.findtext("Note/pitch")
            for direction, c, h in [("next", prev, u - t), ("prev", cur, t - u)]:
                sp = add(c.find("Note"), "Spanner", type="Tie")
                if direction == "next":
                    add(sp, "Tie")
                add(add(add(sp, direction), "location"), "fractions", str(h))
        for n in e.findall("Note") if e is not None else []:
            p = int(n.findtext("pitch"))
            # C-flat, spelling of the sixth in Eb minor and the seventh in Db7.
            if p % 12 == 11:
                n.find("tpc").text = "7"
        if word[-1] in "])":
            add(v, "endTuplet")


def update(root):
    s = root.find("Score")
    records = []
    for row in rows():
        st, m = int(row["谱表"]), int(row["小节"])
        b = bar(s, st, m)
        v = b.find("voice")
        for child in list(v):
            if child.tag in ("Rest", "Chord", "Tuplet", "endTuplet") or (
                child.tag == "StaffText" and "据原录音补录" in "".join(child.itertext())
            ):
                v.remove(child)
        if m in markers:
            label(v, title + "\n" + markers[m] + "\n" + names[st])
        if row["说明"] and (st != 20 or m in (94, 99, 101)):
            label(v, row["说明"])
        write_beat(v, row["实音及节奏"])
        events = list(voice_events(v))
        assert events[-1][1] == 1, (st, m, events[-1][1])
        attacks = iter(map(int, row["起音ms"].split()))
        for j, (chord, beat) in enumerate(events):
            if chord is None or chord.tag != "Chord" or chord.find("Note/Spanner/prev") is not None:
                continue
            ms = next(attacks, None)
            assert ms, (st, m, row)
            h = int(1920 * (events[j + 1][1] - beat))
            ps = "+".join(n.findtext("pitch") for n in chord.findall("Note"))
            records.append((st, m, int(1920 * beat), h, ms, ps if st != 31 else "鼓", row["说明"]))
        assert next(attacks, None) is None
    return records


def build():
    with zipfile.ZipFile(before) as src, zipfile.ZipFile(out / combined, "w") as dst:
        for item in src.infolist():
            data = src.read(item)
            if item.filename.endswith(".mscx") and "/" not in item.filename:
                doc = E.fromstring(data)
                records = update(doc)
                E.indent(doc, space="  ")
                data = E.tostring(doc, encoding="utf-8", xml_declaration=True)
            dst.writestr(item, data)
    with (out / "录音起音.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["谱表", "原小节", "起tick", "长tick", "原轨ms", "实音MIDI", "说明"])
        w.writerows(records)
    print(out / combined, len(records), "onsets")


if __name__ == "__main__":
    build()
