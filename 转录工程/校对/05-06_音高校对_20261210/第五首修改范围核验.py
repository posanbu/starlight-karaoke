from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import xml.etree.ElementTree as E
import json
import hashlib

BASE = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
score = BASE/'成品/05_utsukushiki-hito_管弦总谱.mscz'
with ZipFile(OUT/'校对前快照.zip') as z:
    oldraw = z.read('成品/05_utsukushiki-hito_管弦总谱.mscz')
    oldxml = E.fromstring(z.read('中间产物/MusicXML/05_utsukushiki-hito_管弦总谱.musicxml'))
with ZipFile(BytesIO(oldraw)) as z:
    oldname = next(n for n in z.namelist() if n.endswith('.mscx'))
    oldroot = E.fromstring(z.read(oldname))
    oldentries = {n:z.read(n) for n in z.namelist() if n != oldname}
with ZipFile(score) as z:
    newname = next(n for n in z.namelist() if n.endswith('.mscx'))
    root = E.fromstring(z.read(newname))
    newentries = {n:z.read(n) for n in z.namelist() if n != newname}
assert oldentries == newentries
assert [E.tostring(x) for x in root.findall('Score/Part')] == [E.tostring(x) for x in oldroot.findall('Score/Part')]
import sys
sys.path.insert(0,str(BASE/'中间产物/并行转录_20261210/最终源码快照'))
from patch_fifth_ottavas import native_ranges,voice_events,offset_at

def pitch_map(root):
    result={}
    for si,staff in enumerate(root.findall('Score/Staff'),1):
        ranges=native_ranges(staff) if staff.find(".//Spanner[@type='Ottava']") is not None else []
        bars=[b for b in staff.findall('Measure') if b.find('multiMeasureRest') is None]
        for m,bar in enumerate(bars,1):
            if any(a<=m<=b for a,x,b,y,shift in ranges):
                for voice in bar.findall('voice'):
                    for chord,pos in voice_events(voice):
                        if chord.tag=='Chord':
                            for note in chord.findall('Note'):
                                pitch=int(note.findtext('pitch'))
                                result[note.findtext('eid') or f'new:{si}:{m}:{len(result)}']=(si,m,pitch,pitch+offset_at(ranges,m,pos))
            else:
                for note in bar.findall('.//Chord/Note'):
                    pitch=int(note.findtext('pitch'));result[note.findtext('eid') or f'new:{si}:{m}:{len(result)}']=(si,m,pitch,pitch)
    return result

oldmap=pitch_map(oldroot);newmap=pitch_map(root)
common=oldmap.keys() & newmap.keys()
added={eid:newmap[eid] for eid in newmap.keys()-oldmap.keys()}
removed={eid:oldmap[eid] for eid in oldmap.keys()-newmap.keys()}
assert sorted(added.values())==[(1,234,88,88),(27,267,64,64)]
assert list(removed.values())==[(25,270,73,73)]
changes=[{'eid':eid,'before':oldmap[eid],'after':newmap[eid]} for eid in sorted(common) if oldmap[eid][2]!=newmap[eid][2]]
sounding_changes=[{'eid':eid,'before':oldmap[eid],'after':newmap[eid]} for eid in sorted(common) if oldmap[eid][3]!=newmap[eid][3]]
manifest=OUT/'第五首续校记录.json'
additional=sum(bool(f.get('applied')) for f in json.loads(manifest.read_text())['findings']) if manifest.exists() else 0
assert len(changes)==34+additional+1 # Piano 270 D5 -> D#5; its extra C#5 is separately deleted.
assert len(sounding_changes)==22+additional+1
for si in (27,28):
    assert E.tostring(oldroot.findall('Score/Staff')[si]) == E.tostring(root.findall('Score/Staff')[si])
newxml = E.parse(BASE/'中间产物/MusicXML/05_utsukushiki-hito_管弦总谱.musicxml')
for pid in ('vo1','vo2'):
    assert E.tostring(oldxml.find(f"part[@id='{pid}']")) == E.tostring(newxml.find(f"part[@id='{pid}']"))
report = {'native_pitch_storage_fields_changed':len(changes), 'native_pitch_storage_changes':changes,
          'added_noteheads':added,'removed_noteheads':removed,
          'native_sounding_noteheads_changed':len(sounding_changes),'native_sounding_pitch_changes':sounding_changes,
          'archive_non_score_entries_unchanged':True, 'part_instrument_templates_unchanged':True,
          'vocal_native_and_xml_unchanged':True,
          'native_sha256':hashlib.sha256(score.read_bytes()).hexdigest()}
(OUT/'第五首最终修改范围核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print({k:v for k,v in report.items() if k not in ('native_pitch_storage_changes','native_sounding_pitch_changes')})
