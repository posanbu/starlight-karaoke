"""A concert-pitch listening study. Never insert this study into the player or master."""

from improv_parts import add, convert, readback, E, out
import csv

stem = "02_V_独奏实音待核_m213-220"
# At unstable points show just the pitches either side of the bend.
# A question mark flags an unknown slot, not a positively identified silence.
data = [
    (213, "F4e Gb4h. Ab4e", "455340 455590 457050", "开头滑入 G♭，落点待核"),
    (
        214,
        "A4s Bb4h. ?s Gb4s F4s",
        "457560 457735 459345 459550",
        "A 到 B♭ 滑入。下行与铜管重叠，首个经过音待核",
    ),
    (215, "Eb4q. ?e ?h", "459780", "后半句受遮挡，空拍待核"),
    (216, "?w", "", "木管与铜管齐奏，独奏同奏范围待核"),
    (217, "Ab4h.. Bb4e", "464100 466080", "A♭ 音头与同奏重叠，重复触音待核"),
    (218, "Cb5h Db5q Cb5q", "466240 467430 467920", "滑向 D♭，按实音落点记"),
    (219, "Bb4h. ?q", "468440", "末拍与铜管重叠，收音待核"),
    (220, "F5h Gb5h", "470636 471608", "上滑与颤音不分拆起音，尾部近似"),
]


# Pitch durations in sixteenth units. Actual lip bends remain unquantized in the CSV.
def build():
    root = E.Element("score-partwise", version="4.0")
    add(add(root, "work"), "work-title", "わがままハイウェイ · V")
    add(add(root, "identification"), "creator", "据原录音补录 · 待核稿", type="composer")
    head = add(add(root, "part-list"), "score-part", id="P1")
    add(head, "part-name", "Solo (C)")
    add(head, "part-abbreviation", "Solo")
    part = add(root, "part", id="P1")
    evidence = []
    for m, seq, ms, memo in data:
        b = add(part, "measure", number=str(m))
        if m in (216, 219):
            add(b, "print", **{"new-system": "yes"})

        def mark(txt):
            obj = add(b, "direction", placement="above")
            add(add(obj, "direction-type"), "words", txt, **{"font-size": "9"})
            return obj

        if m == 213:
            attr = add(b, "attributes")
            add(attr, "divisions", 4)
            add(add(attr, "key"), "fifths", -6)
            t = add(attr, "time")
            add(t, "beats", 4)
            add(t, "beat-type", 4)
            cl = add(attr, "clef")
            add(cl, "sign", "G")
            add(cl, "line", 2)
            d = mark("mm.213–220 · 07:35.29–07:52.82 · 4/4 · ♩ = 110")
            add(d, "sound", tempo="110")
            mark("实音 · 疑似萨克斯，管种和同奏待核。空拍表示未知。")
        notes = [
            "上滑落点待核",
            "铜管重叠，经过音待核",
            "后半待核",
            "齐奏，独奏走向待核",
            "A♭ 触音待核",
            "滑至 D♭",
            "末拍待核",
            "尾音近似",
        ]
        mark(str(m) + " · " + notes[m - 213])
        pos = 0
        attacks = iter(ms.split())
        for token in seq.split():
            dot = token.count(".")
            token = token.rstrip(".")
            dur = {"w": 16, "h": 8, "q": 4, "e": 2, "s": 1}[token[-1]]
            dur = sum(dur // (2**i) for i in range(dot + 1))
            n = add(b, "note")
            if token[0] == "?":
                add(n, "rest")
                n.set("print-object", "no")
                evidence.append((m, pos * 120, dur * 120, "", "待核", memo))
            else:
                pitch = add(n, "pitch")
                add(pitch, "step", token[0])
                if "b" in token:
                    add(pitch, "alter", -1)
                add(pitch, "octave", token[-2])
                evidence.append(
                    (m, pos * 120, dur * 120, next(attacks), token[:-1].replace("b", "♭"), memo)
                )
            add(n, "duration", dur)
            add(
                n,
                "type",
                {"w": "whole", "h": "half", "q": "quarter", "e": "eighth", "s": "16th"}[token[-1]],
            )
            for _ in range(dot):
                add(n, "dot")
            pos += dur
        assert pos == 16 and not next(attacks, None), (m, pos)
    E.indent(root)
    E.ElementTree(root).write(out / (stem + ".musicxml"), encoding="utf-8", xml_declaration=True)
    with (out / "独奏待核.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["小节", "起tick", "长tick", "原轨ms", "实音", "说明"])
        w.writerows(evidence)


if __name__ == "__main__":
    build()
    convert([(stem + ".musicxml", stem + ".mscz")])
    convert([(stem + ".mscz", stem + "-read.musicxml", stem + ".pdf")])
    readback(stem)
