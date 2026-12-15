"""Rebuild independent MuseScore extracts from the annotated native editions."""

from copy import deepcopy
from pathlib import Path
from xml.etree import ElementTree as E
import os
import subprocess
from source import P, X

mscore = os.environ.get("MSCORE", "mscore")
out = X / "分谱"
out.mkdir(exist_ok=True)
review = P / "转录工程/校对"
scores = {
    2: next((review / "绝交配器_20261215").glob("02*.mscz")),
    3: next((review / "器乐补录_20261215").glob("03*.mscz")),
}
pieces = [
    (
        2,
        "鼓组",
        29,
        [115],
        "m.115 · 04:12.953–04:13.66 · 4/4 · 无固定音高，前四高后两低，鼓件待核",
    ),
    (
        2,
        "钢琴",
        19,
        [94, 95],
        "mm.94–95 · 03:26.33–03:29.32 · 4/4 · 实音，右手从 m.94 第四拍起",
    ),
    (
        2,
        "贝斯",
        28,
        [77, 85],
        "m.77 · 02:43.40 / m.85 · 03:02.75 · 4/4 · 分段摘录，实音低八度，第四拍待核",
    ),
    (
        3,
        "电钢琴",
        18,
        list(range(239, 245)),
        "mm.239–244 · 05:40.01–05:50.64 · 4/4 · 实音，右手",
    ),
    (
        3,
        "萨克斯",
        -1,
        list(range(252, 262)),
        "mm.252–261 · 06:04.44–06:21.10 · 4/4 · 降 E 中萨记谱，实音低大六度，录音管种待核",
    ),
]


def convert(src, dst):
    subprocess.run([mscore, "-o", str(dst), str(src)], check=True)


def build(i, title, number, bars, legend):
    album = "わがままハイウェイ" if i == 2 else "MEDAL SUZDAL PANIC ◎○●"
    stem = f"0{i}_{title}_m{bars[0]}-{bars[-1]}"
    xml = E.parse(out / f"0{i}.musicxml").getroot()
    idx = number - 1 if number > 0 else -1
    p = xml.findall("part")[idx]
    doc = E.Element("score-partwise", version="4.0")
    E.SubElement(E.SubElement(doc, "work"), "work-title").text = album + " · " + title
    E.SubElement(
        E.SubElement(doc, "identification"), "creator", type="composer"
    ).text = "据原录音补录"
    header = deepcopy(xml.findall("part-list/score-part")[idx])
    E.SubElement(doc, "part-list").append(header)
    part = E.SubElement(doc, "part", id=header.get("id"))
    # Carry the active meter, spelling, staff clefs and transposition into the excerpt.
    state = {}
    for j, m in enumerate(p.findall("measure"), 1):
        for attr in m.findall("attributes/*"):
            state[attr.tag, attr.get("number", "")] = deepcopy(attr)
        if j not in bars:
            continue
        dest = E.SubElement(part, "measure", number=str(j))
        if j == bars[0]:
            attrs = E.SubElement(dest, "attributes")
            for tag in ("divisions", "key", "time", "staves", "clef", "transpose"):
                for (name, _), item in state.items():
                    if name == tag:
                        attrs.append(item)
        elif m.find("attributes") is not None:
            dest.append(deepcopy(m.find("attributes")))
        if j == bars[0] or title == "贝斯":
            text = (
                legend
                if title != "贝斯"
                else (
                    "m.77 · 02:43.40–02:45.30"
                    if j == 77
                    else "m.85 · 03:02.75–03:04.52"
                )
                + " · 4/4 · 实音 E♭1，记谱高八度，末拍待核"
            )
            direction = E.SubElement(dest, "direction", placement="above")
            E.SubElement(E.SubElement(direction, "direction-type"), "words").text = text
        for item in m:
            if item.tag not in ("note", "backup", "forward"):
                continue
            n = deepcopy(item)
            for el in n.iter():
                for attr in ("default-x", "default-y", "relative-x", "relative-y"):
                    el.attrib.pop(attr, None)
            for inst in [] if title == "鼓组" else n.findall("instrument"):
                n.remove(inst)
            dest.append(n)
    E.indent(doc)
    source = out / (stem + ".musicxml")
    E.ElementTree(doc).write(source, encoding="UTF-8", xml_declaration=True)
    convert(source, out / (stem + ".mscz"))
    convert(out / (stem + ".mscz"), out / (stem + "-read.musicxml"))
    read = E.parse(out / (stem + "-read.musicxml")).getroot()
    assert len(read.findall("part/measure")) == len(bars)

    def pitches(root):
        return [
            (n.findtext("step"), n.findtext("alter", "0"), n.findtext("octave"))
            for n in root.findall("part/measure/note/pitch")
        ]

    if title == "鼓组":
        assert len(read.findall("part/measure/note/unpitched")) == 6
    assert pitches(doc) == pitches(read), (stem, pitches(doc), pitches(read))
    print(
        stem,
        len(pitches(read)),
        read.findtext(".//transpose/chromatic"),
        read.findtext(".//transpose/octave-change"),
        flush=True,
    )


if __name__ == "__main__":
    for song, path in scores.items():
        convert(path, out / f"0{song}.musicxml")
    for piece in pieces:
        build(*piece)
