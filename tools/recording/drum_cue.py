"""Append an unpitched fill. MIDI sounds are playback proxies, not a drum identification."""

from copy import deepcopy
from fractions import Fraction
import csv
import json
import zipfile
import xml.etree.ElementTree as ET
from add import add, label, note
from source import P, X

folder = P / "转录工程/校对/绝交配器_20261215"
source = next((P / "转录工程/校对/唱段低音_20261215").glob("02*.mscz"))
target = X / "02_wagamama-highway_钢琴低音鼓组补录.mscz"


def append(score):
    lengths = json.loads((P / "config/native/02.json").read_text())["length"]
    hits = list(csv.DictReader((folder / "鼓组起音.csv").open(encoding="utf-8-sig")))
    part = deepcopy(score.findall("Part")[13])
    part.set("id", "29")
    for el in part.iter():
        for item in el.findall("eid") + el.findall("barLineSpan"):
            el.remove(item)
    part.find("trackName").text = "Drums (recording cue)"
    inst = part.find("Instrument")
    inst.set("id", "drumset")
    for tag, val in {
        "trackName": "Drums",
        "longName": "Drums (rhythm cue)",
        "shortName": "Dr.",
        "instrumentId": "drum.group.set",
    }.items():
        inst.find(tag).text = val
    drum = inst.find("Drum")
    second = deepcopy(drum)
    inst.insert(list(inst).index(drum) + 1, second)
    for k, (item, mid) in enumerate([(drum, 48), (second, 45)]):
        item.set("pitch", str(mid))
        item.find("name").text = ("High" if not k else "Low") + " attack (cue)"
        item.find("panelColumn").text = str(k)
        for el in item.findall("shortcut"):
            item.remove(el)
    inst.find("Channel/program").set("value", "0")
    inst.find("Channel/midiPort").text = "7"
    score.insert(list(score).index(score.find("Staff")), part)
    staff = add(score, "Staff", id="31")
    m = 0
    for old in score.findall("Staff")[13].findall("Measure"):
        measure = add(staff, "Measure", **old.attrib)
        if old.find("multiMeasureRest") is not None:
            measure.append(deepcopy(old.find("multiMeasureRest")))
            rest = add(add(measure, "voice"), "Rest")
            add(rest, "durationType", "measure")
            add(rest, "duration", old.findtext("voice/Rest/duration"))
            continue
        m += 1
        v = add(measure, "voice")
        for t in old.findall("voice/*"):
            if t.tag == "TimeSig" or (m == 1 and t.tag == "Clef"):
                el = deepcopy(t)
                for item in el.findall("eid") + el.findall("linkedTo"):
                    el.remove(item)
                v.append(el)
        if m == 115:
            label(
                v,
                "据原录音补录 · わがままハイウェイ\nm.115 · 04:12.953–04:13.66 · 4/4\n鼓组节奏，前四高后两低，鼓件待核",
            )
            for k, row in enumerate(hits):
                assert int(row["起tick"]) == k * 120
                note(v, 48 if row["相对声区"] == "高" else 45, "s")
            note(v, None, "e")
            note(v, None, "h")
        else:
            rest = add(v, "Rest")
            add(rest, "durationType", "measure")
            h = Fraction(lengths[m - 1], 1920)
            add(rest, "duration", f"{h.numerator}/{h.denominator}")
    assert m == 223 and len(hits) == 6


if __name__ == "__main__":
    with zipfile.ZipFile(source) as z, zipfile.ZipFile(target, "w") as out:
        for info in z.infolist():
            data = z.read(info.filename)
            if info.filename.endswith(".mscx") and "/" not in info.filename:
                doc = ET.fromstring(data)
                append(doc.find("Score"))
                ET.indent(doc, space="  ")
                data = ET.tostring(doc, encoding="utf-8", xml_declaration=True)
            out.writestr(info, data)
    print(target)
