"""Repair song 5's oboe/English-horn key events after MuseScore import.

Source PDF131/133: written keys m144 +1, m154 -2, m163 -3, m166 -2.
The corresponding concert keys are 0, -3, -3, -2. MuseScore 4.7.6 stores
these separately as concertKey / actualKey; absent actualKey means equality.
No notes or instrument templates are changed. Input and output must differ.
"""
from pathlib import Path
from zipfile import ZipFile
import argparse
import copy
import xml.etree.ElementTree as E


def repair(root):
    staves = root.findall('Score/Staff')
    assert len(staves) == 34
    staff = staves[3]
    bars = [b for b in staff.findall('Measure') if b.find('multiMeasureRest') is None]
    assert len(bars) == 328
    before = copy.deepcopy(root)
    changes = []
    # Align the existing instrument-change objects with the XML/source timeline.
    # Both old-to-new intervals contain only rests, so sounding notes are untouched.
    for allowed, new, iid in [((144,146), 144, 'english-horn'), ((163,164,166), 163, 'oboe')]:
        target = bars[new-1].find('voice')
        matching = [(m,c) for m in allowed for c in bars[m-1].find('voice').findall('InstrumentChange')
                    if c.find('Instrument').get('id') == iid]
        assert len(matching) == 1
        old, change = matching[0]
        if old == new:
            continue
        oldvoice = bars[old-1].find('voice')
        index = list(oldvoice).index(change)
        if index:
            assert list(oldvoice)[-1] is change
            location = list(oldvoice)[index-1]
            assert location.tag == 'location'
            assert location.findtext('fractions') == '-1/2'
            oldvoice.remove(location)
        assert all(b.find('.//Chord') is None for b in bars[min(old,new)-1:max(old,new)-1])
        oldvoice.remove(change)
        target.insert(0, change)
        changes.append({'instrument': iid, 'old_measure': old, 'new_measure': new})
    for m, concert, written in [(144, 0, 1), (154, -3, -2), (163, -3, -3), (166, -2, -2)]:
        voice = bars[m-1].find('voice')
        keys = voice.findall('KeySig')
        assert len(keys) <= 1
        if keys:
            key = keys[0]
        else:
            assert m in (163, 166)
            key = E.Element('KeySig')
            voice.insert(1 if list(voice)[0].tag == 'InstrumentChange' else 0, key)
        oldvalues = (key.findtext('concertKey'), key.findtext('actualKey'))
        ck = key.find('concertKey')
        if ck is None:
            ck = E.SubElement(key, 'concertKey')
        ck.text = str(concert)
        ak = key.find('actualKey')
        if concert != written:
            if ak is None:
                ak = E.SubElement(key, 'actualKey')
            ak.text = str(written)
        elif ak is not None:
            key.remove(ak)
        if m in (144, 163) and key.find('forInstrumentChange') is None:
            E.SubElement(key, 'forInstrumentChange').text = '1'
        newvalues = (key.findtext('concertKey'), key.findtext('actualKey'))
        if oldvalues != newvalues:
            changes.append({'measure': m, 'old_key_fields': oldvalues,
                            'new_key_fields': newvalues, 'written_fifths': written})
    # Everything outside this staff is unchanged, including vocal staves.
    for i, (a, b) in enumerate(zip(staves, before.findall('Score/Staff'))):
        if i != 3:
            assert E.tostring(a) == E.tostring(b)
    oldstaff = before.findall('Score/Staff')[3]
    assert [E.tostring(n) for n in staff.findall('.//Note')] == [E.tostring(n) for n in oldstaff.findall('.//Note')]
    assert sorted(E.tostring(i) for i in staff.findall('.//InstrumentChange')) == sorted(E.tostring(i) for i in oldstaff.findall('.//InstrumentChange'))
    oldbars = [b for b in oldstaff.findall('Measure') if b.find('multiMeasureRest') is None]
    for m, (a, b) in enumerate(zip(bars, oldbars), 1):
        if m not in (144, 146, 154, 163, 164, 166):
            assert E.tostring(a) == E.tostring(b)
    return changes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source', type=Path)
    ap.add_argument('output', type=Path)
    args = ap.parse_args()
    assert args.source.resolve() != args.output.resolve()
    with ZipFile(args.source) as z:
        entries = [(i, z.read(i.filename)) for i in z.infolist()]
        comment = z.comment
    name = next(i.filename for i, data in entries if i.filename.endswith('.mscx'))
    root = E.fromstring(next(data for i, data in entries if i.filename == name))
    changes = repair(root)
    with ZipFile(args.output, 'w') as z:
        z.comment = comment
        for info, data in entries:
            z.writestr(info, E.tostring(root, encoding='utf-8', xml_declaration=True)
                       if info.filename == name else data)
    with ZipFile(args.output) as z:
        assert z.testzip() is None
    print(changes)


if __name__ == '__main__':
    main()
