from pathlib import Path
from collections import Counter
from zipfile import ZipFile
import xml.etree.ElementTree as E
import json, argparse, io
import sys
BASE=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'中间产物/并行转录_20261210/最终源码快照'))
from patch_fifth_ottavas import native_ranges, voice_events, offset_at
report={}
ap=argparse.ArgumentParser()
ap.add_argument('--snapshot', action='store_true')
ap.add_argument('--song', choices=('05','06'))
args=ap.parse_args()
for song in ((args.song,) if args.song else ('05','06')):
 xp=next((BASE/'中间产物/MusicXML').glob(song+'*管弦总谱.musicxml')); np=BASE/'成品'/xp.with_suffix('.mscz').name
 xr=E.parse(xp).getroot()
 native_source=np
 if args.snapshot:
  with ZipFile(OUT/'校对前快照.zip') as snapshot:
   native_source=io.BytesIO(snapshot.read(str(np.relative_to(BASE))))
   xr=E.fromstring(snapshot.read(str(xp.relative_to(BASE))))
 with ZipFile(native_source) as z:nr=E.fromstring(z.read(next(n for n in z.namelist() if n.endswith('.mscx'))))
 staves=nr.findall('Score/Staff');off=0;bad=[];countbad=[];range_notes=[];total=0
 for part,npart in zip(xr.findall('part'),nr.findall('Score/Part')):
  pid=part.get('id');count=len(npart.findall('Staff'));ss=staves[off:off+count];off+=count
  sm=[[b for b in s.findall('Measure') if b.find('multiMeasureRest') is None] for s in ss]
  ottavas=[native_ranges(s) if s.find(".//Spanner[@type='Ottava']") is not None else [] for s in ss]
  tr=0
  for mi,bar in enumerate(part.findall('measure')):
   for t in bar.findall('attributes/transpose'):tr=int(t.findtext('chromatic','0'))+12*int(t.findtext('octave-change','0'))
   native=[n for s in sm for n in s[mi].findall('.//Note')]
   xn=[n for n in bar.findall('note') if n.find('rest') is None]
   if len(native)!=len(xn):countbad.append([pid,mi+1,len(xn),len(native)])
   if any(n.find('pitch') is None for n in xn):continue
   expected=Counter()
   for n in xn:
    p=n.find('pitch');midi=12*(int(p.findtext('octave'))+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[p.findtext('step')]+int(p.findtext('alter','0'))+tr
    expected[midi]+=1;total+=1
   actual=Counter()
   for staff_bars,ranges in zip(sm,ottavas):
    if any(a<=mi+1<=b for a,at,b,bt,shift in ranges):
     for voice in staff_bars[mi].findall('voice'):
      for event,onset in voice_events(voice):
       if event.tag=='Chord':
        for note in event.findall('Note'):actual[int(note.findtext('pitch'))+offset_at(ranges,mi+1,onset)]+=1
    else:actual.update(int(n.findtext('pitch')) for n in staff_bars[mi].findall('.//Chord/Note'))
   if expected!=actual:bad.append({'part':pid,'measure':mi+1,'xml_expected':dict(expected),'native':dict(actual)})
 report[song]={'pitched_noteheads_compared':total,'note_count_differences':countbad,'sounding_pitch_bag_differences':bad,'limitations':'Compares native Note.pitch plus staff ottava offset against XML sounding pitch per part/bar. Not source pitch validation; chord timing and spelling require separate checks.'}
 print(song,'compared',total,'count mismatches',len(countbad),'pitch mismatches',len(bad));print(json.dumps(bad[:15],ensure_ascii=False))
(OUT/('原生一致性初检.json' if args.snapshot else '原生一致性复检.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2))
