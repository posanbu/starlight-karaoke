"""Add two repeated bass attacks in a separate recording-cue staff (02 only)."""

from copy import deepcopy
from fractions import Fraction
import csv
import json
import zipfile
import xml.etree.ElementTree as ET
from add import add, label, note
from source import P, X

review = P / "转录工程/校对/唱段低音_20261215"
source = next((P / "转录工程/校对/器乐补录_20261215").glob("02_*.mscz"))
target = X / "02_wagamama-highway_钢琴与低音补录.mscz"


def append(score):
    lengths = json.loads((P / "config/native/02.json").read_text(encoding="utf8"))[
        "length"
    ]
    with (review / "低音补录.csv").open(encoding="utf-8-sig") as f:
        cues = {int(r["小节"]): r for r in csv.DictReader(f)}
    # Neutral bass cue. Its part sounds an octave below written pitch.
    part = deepcopy(score.findall("Part")[-1])
    assert part.findtext("trackName") == "Contrabass"
    part.set("id", "28")
    for el in part.iter():
        for item in el.findall("eid"):
            el.remove(item)
    part.find("trackName").text = "Bass (recording cue)"
    inst = part.find("Instrument")
    inst.set("id", "bass-guitar")
    for tag, value in {
        "longName": "Bass (recording cue)",
        "shortName": "Bass",
        "trackName": "Bass",
        "instrumentId": "pluck.bass",
        "concertClef": "F",
        "minPitchA": "23",
    }.items():
        inst.find(tag).text = value
    for el in list(inst):
        if el.tag in ("Channel", "Articulation", "glissandoStyle"):
            inst.remove(el)
    channel = add(inst, "Channel")
    add(channel, "program", value="33")
    add(channel, "synti", "Fluid")
    add(channel, "midiPort", "6")
    add(channel, "midiChannel", "2")
    score.insert(list(score).index(score.find("Staff")), part)
    staff = add(score, "Staff", id="30")
    assert len(lengths) == 223
    m = 0
    for old in score.findall("Staff")[28].findall("Measure"):
        if old.find("multiMeasureRest") is not None:
            # MuseScore stores a display-only measure on every staff.
            measure = add(staff, "Measure", **old.attrib)
            measure.append(deepcopy(old.find("multiMeasureRest")))
            rest = add(add(measure, "voice"), "Rest")
            add(rest, "durationType", "measure")
            add(rest, "duration", old.findtext("voice/Rest/duration"))
            continue
        m += 1
        h = lengths[m-1]
        voice = add(add(staff, "Measure", **old.attrib), "voice")
        for tag in old.findall("voice/*"):
            if tag.tag in ("KeySig", "TimeSig") or (m == 1 and tag.tag == "Clef"):
                item = deepcopy(tag)
                for id_ in item.findall("eid") + item.findall("linkedTo"):
                    item.remove(id_)
                voice.append(item)
        if m in cues:
            row = cues[m]
            assert int(row["MIDI"]) == 27 and h == 1920 and int(row["长tick"]) == 1440
            label(
                voice,
                "据原录音补录 · わがままハイウェイ\nm.%d · %s · Bass\n实音 E♭1，第四拍滑奏待核"
                % (m, row["录音"]),
            )
            note(voice, 27, "h.")
            note(voice, None, "q")
            add(voice.find("Rest"), "visible", 0)
        else:
            rest = add(voice, "Rest")
            add(rest, "durationType", "measure")
            length = Fraction(h, 1920)
            add(rest, "duration", f"{length.numerator}/{length.denominator}")


if __name__ == "__main__":
    with zipfile.ZipFile(source) as z, zipfile.ZipFile(target, "w") as out:
        for item in z.infolist():
            data = z.read(item.filename)
            if item.filename.endswith(".mscx") and "/" not in item.filename:
                doc = ET.fromstring(data)
                append(doc.find("Score"))
                ET.indent(doc, space="  ")
                data = ET.tostring(doc, encoding="utf-8", xml_declaration=True)
            out.writestr(item, data)
    print(target)
