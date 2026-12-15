"""Read the merged native score in MuseScore, then round-trip independent parts."""

from copy import deepcopy
from xml.etree import ElementTree as E
import os, json, subprocess, zipfile, sys
from improv import out, combined, markers, rows
from add import add

editions = {
    "H": (94, 101, [20, 30, 31]),
    "F": (69, 76, [30, 31]),
    "G": (77, 93, [30]),
    "N": (133, 140, [30]),
}
tempi = {69: 103, 72: 106, 77: 100, 92: 99, 94: 99, 133: 126}
titles = {20: "钢琴", 30: "贝斯", 31: "鼓组"}
description = {
    20: "实音 · 主线与叠音，伴奏省略",
    30: "低音谱表 · 实音比记谱低八度",
    31: "单线谱 · 只记强击，鼓件待核",
}
indices = {20: 18, 30: 27, 31: 28}
mscore = os.environ.get("MSCORE", "mscore")


def convert(jobs):
    job = out / "export.json"
    job.write_text(
        json.dumps(
            [{"in": str(out / src), "out": [str(out / d) for d in dst]} for src, *dst in jobs]
        )
    )
    subprocess.run([mscore, "-j", str(job)], check=True)


def excerpt(xml, group, staves):
    first, last, _ = editions[group]
    partname = titles[staves[0]] if len(staves) == 1 else "合奏"
    stem = f"02_{group}_{partname}_m{first}-{last}"
    doc = E.Element("score-partwise", version="4.0")
    add(add(doc, "work"), "work-title", "わがままハイウェイ · " + partname)
    add(add(doc, "identification"), "creator", "据原录音补录", type="composer")
    headers = add(doc, "part-list")
    for st in staves:
        part = xml.findall("part")[indices[st]]
        head = deepcopy(xml.find('part-list/score-part[@id="' + part.get("id") + '"]'))
        headers.append(head)
        dest = add(doc, "part", id=part.get("id"))
        state = {}
        for m, b in enumerate(part.findall("measure"), 1):
            if m > last:
                break
            for x in b.findall("attributes/*"):
                if (
                    x.tag in ("divisions", "time", "key", "transpose", "clef", "staff-details")
                    and x.get("number", "1") == "1"
                ):
                    state[x.tag] = deepcopy(x)
            if m < first:
                continue
            measure = add(dest, "measure", number=str(m))
            if m == first:
                attrs = add(measure, "attributes")
                for name in ["divisions", "key", "time", "clef", "staff-details", "transpose"]:
                    if name in state:
                        a = state[name]
                        a.attrib.pop("number", None)
                        attrs.append(a)
            elif b.find("attributes") is not None:
                measure.append(deepcopy(b.find("attributes")))

            def line(text):
                t = add(measure, "direction", placement="above")
                add(add(t, "direction-type"), "words", text, **{"font-size": "9"})
                return t

            if m == first:
                if st == staves[0]:
                    d = line(markers[m] + " · 4/4")
                    tempo = add(add(d, "direction-type"), "metronome")
                    add(tempo, "beat-unit", "quarter")
                    add(tempo, "per-minute", tempi[first])
                    add(d, "sound", tempo=str(tempi[first]))
                line(description[st])
            if m in tempi and m != first and st == staves[0]:
                mark = add(measure, "direction", placement="above")
                metro = add(add(mark, "direction-type"), "metronome")
                add(metro, "beat-unit", "quarter")
                add(metro, "per-minute", tempi[m])
                add(mark, "sound", tempo=str(tempi[m]))
            if m == 91 and st == staves[0]:
                line("rit.")
            comment = next(
                (r["说明"] for r in rows() if int(r["谱表"]) == st and int(r["小节"]) == m), ""
            )
            if comment:
                line(comment)
            for item in b:
                if item.tag == "backup":
                    break
                if item.tag not in ("harmony", "note"):
                    continue
                n = deepcopy(item)
                for el in n.iter():
                    for key in ("default-x", "default-y", "relative-x", "relative-y"):
                        el.attrib.pop(key, None)
                for child in n.findall("staff") + ([] if st == 31 else n.findall("instrument")):
                    n.remove(child)
                measure.append(n)
    E.indent(doc)
    E.ElementTree(doc).write(out / (stem + ".musicxml"), encoding="utf-8", xml_declaration=True)
    return stem


def readback(stem):
    def check(path):
        parts = E.parse(path).findall("part")
        data = []
        for p in parts:
            line = []
            for b in p.findall("measure"):
                div = int(b.findtext("attributes/divisions") or div)
                acc = 0
                for n in b.findall("note"):
                    if n.find("chord") is None:
                        acc += int(n.findtext("duration", "0"))
                    if n.find("pitch") is not None:
                        k = n.find("pitch")
                        line.append(
                            (k.findtext("step"), k.findtext("alter", "0"), k.findtext("octave"))
                        )
                    if n.find("unpitched") is not None:
                        line.append("drum")
                assert acc == 4 * div, (path, b.get("number"), acc, div)
            data.append((len(p.findall("measure")), p.findtext(".//transpose/octave-change"), line))
        return data

    orig = check(out / (stem + ".musicxml"))
    final = check(out / (stem + "-read.musicxml"))
    assert orig == final, (stem, orig, final)
    print(stem, [(n, shift, len(a)) for n, shift, a in final])


def main():
    if "--reuse-xml" not in sys.argv:
        convert([(combined, "all.musicxml", combined.replace(".mscz", ".pdf"), "full-check.mscz")])
    xml = E.parse(out / "all.musicxml")
    stems = [
        excerpt(xml, k, v)
        for k, (a, b, group) in editions.items()
        for v in [[st] for st in group] + ([group] if len(group) > 1 else [])
    ]
    convert([(s + ".musicxml", s + ".mscz") for s in stems])
    convert([(s + ".mscz", s + "-read.musicxml", s + ".pdf") for s in stems])
    for s in stems:
        readback(s)


if __name__ == "__main__":
    main()
