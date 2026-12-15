"""Recreate two editable score variants in build/recording without changing the originals."""

from source import *
from copy import deepcopy
from fractions import Fraction as F
import re, json, shutil, sys

Q = X


def add(parent, tag, text=None, **attrs):
    el = E.SubElement(parent, tag, **attrs)
    if text != None:
        el.text = str(text)
    return el


def tpc(p):
    return [14, 9, 16, 11, 18, 13, 8, 15, 10, 17, 12, 7][p % 12]


dt = {
    "w": "whole",
    "h": "half",
    "q": "quarter",
    "e": "eighth",
    "s": "16th",
    "z": "16th",
}


def note(v, which, typ, link=None, sax=False):
    rest = which == None
    c = add(v, "Rest" if rest else "Chord")
    if "." in typ:
        add(c, "dots", typ.count("."))
    add(c, "durationType", dt[typ[0]])
    if typ == "z":
        add(c, "acciaccatura")
    if rest:
        return
    for p in [which] if type(which) == int else which:
        n = add(c, "Note")
        add(n, "pitch", p)
        add(n, "tpc", tpc(p))
        if sax:
            add(n, "tpc2", tpc(p) + 3)
        if link:
            sp = add(n, "Spanner", type="Tie")
            if link == "next":
                add(sp, "Tie")
            loc = add(add(sp, link), "location")
            f = 1 if link == "next" else -1
            add(loc, "measures", f)
            add(loc, "fractions", str(-f * 7) + "/8")
    return c


def tuplet(v, events):
    x = add(v, "Tuplet")
    add(x, "normalNotes", 2)
    add(x, "actualNotes", 3)
    add(x, "baseNote", "eighth")
    t = add(x, "Number")
    add(t, "style", "tuplet")
    add(t, "text", "3")
    for n, l in events:
        note(v, n, l)
    add(v, "endTuplet")


def label(v, text):
    x = add(v, "StaffText")
    if "mm.252" in text:
        add(x, "offset", x="-16", y="0")
    f = add(add(x, "text"), "font", size="8")
    f.tail = text


def voice(s, sid, b):
    v = bar(s, sid, b).find("voice")
    sl = v.findall("Chord")
    assert len(sl) == 4 and all(
        n.findtext("Note/head") == "slash" and n.findtext("Note/play") == "0"
        for n in sl
    )
    for e in sl:
        v.remove(e)
    return v


def saxstaff(s):
    part = deepcopy(s.findall("Part")[2])
    part.set("id", "27")
    for e in part.findall(".//eid"):
        e.text = None
    for e in list(part.iter()):
        for x in e.findall("eid"):
            e.remove(x)
    for el in list(part.find("Staff")):
        if el.tag != "StaffType":
            part.find("Staff").remove(el)
    part.find("trackName").text = "Alto Saxophone in E♭ (recording cue)"
    instr = part.find("Instrument")
    instr.set("id", "alto-saxophone")
    changes = {
        "longName": "Alto Saxophone in E♭",
        "shortName": "A. Sax.",
        "trackName": "Alto Saxophone",
        "transposeDiatonic": "-5",
        "transposeChromatic": "-9",
        "minPitchP": "49",
        "maxPitchP": "81",
        "minPitchA": "49",
        "maxPitchA": "81",
        "instrumentId": "wind.reed.saxophone.alto",
    }
    for tag, text in changes.items():
        instr.find(tag).text = text
    ch = instr.find("Channel")
    ch.find("program").set("value", "65")
    ch.find("midiPort").text = "6"
    ch.find("midiChannel").text = "1"
    s.insert(list(s).index(s.find("Staff")), part)
    staff = add(s, "Staff", id="29")
    ms = []
    for orig in s.find('Staff[@id="3"]').findall("Measure"):
        m = add(staff, "Measure", **orig.attrib)
        v = add(m, "voice")
        if orig.find("multiMeasureRest") != None:
            m.insert(0, deepcopy(orig.find("multiMeasureRest")))
            rest = add(v, "Rest")
            add(rest, "durationType", "measure")
            add(
                rest,
                "duration",
                orig.findtext("voice/Rest/duration", orig.get("len", "1/1")),
            )
            continue
        ms.append(m)
        k = len(ms)
        for e in orig.findall("voice/*"):
            if e.tag in ("KeySig", "TimeSig") or e.tag == "Clef" and k == 1:
                tag = deepcopy(e)
                for rn in tag.findall("eid"):
                    tag.remove(rn)
                if e.tag == "KeySig":
                    tag.find("actualKey").text = str(
                        int(tag.findtext("concertKey")) + 3
                    )
                v.append(tag)
        if k not in sax:
            rest = add(v, "Rest")
            add(rest, "durationType", "measure")
            add(
                rest,
                "duration",
                str(F(3, 4) if k == 9 else F(6, 4) if k in (22, 104) else "1/1"),
            )
        else:
            for j, event in enumerate(sax[k]):
                if k == 252 and j == 0:
                    label(
                        v,
                        "据原录音补录 · MEDAL SUZDAL PANIC ◎○●\n06:04.44–06:21.10 · mm.252–261\n降 E 中萨移调谱 · 录音管种待核",
                    )
                note(v, *event, sax=True)
    assert len(ms) == 322


sax = {
    252: [(None, "h."), (60, "q")],
    253: [(67, "h."), (60, "q")],
    254: [(65, "q"), (63, "q"), (62, "q."), (63, "e")],
    255: [(60, "h.."), (58, "e", "next")],
    256: [(58, "h", "prev"), (None, "h")],
    257: [(63, "h"), (56, "q"), (63, "q")],
    258: [(65, "q"), (63, "q"), (62, "q."), (63, "e")],
    259: [(70, "h"), (None, "s"), (60, "s"), (68, "e"), (67, "e")],
    260: [(65, "h"), (None, "h")],
    261: [(66, "h"), (68, "h")],
}
# 259 高音到 C 的换气非常短，C 是第三拍后半的弱起。
sax[259] = [(70, "h"), (None, "e"), (60, "e"), (68, "e"), (67, "e")]


def main(i):
    z = zipfile.ZipFile(path(i))
    member = next(p for p in z.namelist() if p.endswith(".mscx") and "/" not in p)
    src = z.read(member)
    root = E.fromstring(src)
    s = root.find("Score")
    if i == 2:
        v = voice(s, 20, 94)
        slashes = bar(get(2), 20, 94).findall("voice/Chord")
        label(
            v,
            "据原录音补录 · わがままハイウェイ\n03:26.33–03:29.32 · mm.94–95（钢琴上声部）",
        )
        v.extend(slashes[:3])
        tuplet(v, [(71, "e"), (73, "e"), (75, "e")])
        v = voice(s, 20, 95)
        note(v, 77, "q")
        tuplet(v, [(None, "q"), (78, "e")])
        note(v, 79, "z")
        tuplet(v, [(80, "q"), (77, "e")])
        tuplet(v, [(None, "e"), (75, "q")])
    else:
        v = voice(s, 19, 239)
        label(
            v,
            "据原录音补录 · MEDAL SUZDAL PANIC ◎○●\n05:40.01–05:50.64 · mm.239–244（电钢琴右手）",
        )
        note(v, [58, 63, 67], "w")
        v = voice(s, 19, 240)
        note(v, None, "h")
        note(v, [65, 67, 70], "h")
        v = voice(s, 19, 241)
        note(v, [62, 63, 67, 70], "h.")
        note(v, None, "e")
        note(v, 74, "s")
        note(v, 75, "s")
        v = voice(s, 19, 242)
        note(v, 74, "e")
        note(v, 70, "q")
        note(v, 67, "q")
        note(v, 65, "q.")
        v = voice(s, 19, 243)
        note(v, [60, 63, 67], "w")
        v = voice(s, 19, 244)
        note(v, [60, 63, 72], "w")
        saxstaff(s)
    target = Q / (path(i).stem + "_据原录音补录.mscz")
    E.indent(root, space="  ")
    new = E.tostring(root, encoding="utf-8", xml_declaration=True)
    with zipfile.ZipFile(target, "w") as out:
        for entry in z.infolist():
            out.writestr(
                entry, new if entry.filename == member else z.read(entry.filename)
            )
    print(target)


if __name__ == "__main__":
    main(2)
    main(3)
