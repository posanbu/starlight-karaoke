"""Structural audit of serialized XML. Does not assert musical accuracy."""
from pathlib import Path
from fractions import Fraction as F
import json, xml.etree.ElementTree as X
ROOT=Path(__file__).resolve().parents[2]
FILES=['01_wild-screen-baroque.musicxml','02_wagamama-highway.musicxml','03_medal-suzdal-panic.musicxml','04_pen-chikara-katana.musicxml']
results=[]
for filename in FILES:
 root=X.parse(ROOT/'中间产物'/'MusicXML'/filename).getroot();issues=[];tie_issues=[];pitches=0;rests=0;forwards=0;measure_counts=[]
 for part in root.findall('part'):
  pid=part.get('id');div=1;length=F(4);absolute=F(0);active={};measure_counts.append(len(part.findall('measure')))
  for bar in part.findall('measure'):
   m=int(bar.get('number'));pos=F(0);peak=F(0);last_onset={};occupied={}
   for e in bar:
    if e.tag=='attributes':
     if e.find('divisions') is not None:div=int(e.findtext('divisions'))
     if e.find('time') is not None:length=F(int(e.findtext('time/beats'))*4,int(e.findtext('time/beat-type')))
    elif e.tag in ('backup','forward'):
     dur=F(int(e.findtext('duration')),div);pos+=(-dur if e.tag=='backup' else dur);peak=max(peak,pos)
     if e.tag=='forward':forwards+=1
     if pos<0:issues.append([pid,m,'negative cursor',str(pos)])
    elif e.tag=='note':
     voice=e.findtext('voice','1');staff=e.findtext('staff','1');grace=e.find('grace') is not None;chord=e.find('chord') is not None;dur=F(int(e.findtext('duration','0')),div)
     onset=last_onset.get(voice,pos) if chord else pos
     if not chord:last_onset[voice]=pos;pos+=dur
     peak=max(peak,pos)
     if not chord and not grace:
      for start,end in occupied.setdefault(voice,[]):
       if onset<end and onset+dur>start:issues.append([pid,m,'voice overlap',voice,str(onset)])
      occupied[voice].append((onset,onset+dur))
     if e.find('rest') is not None:rests+=1
     if e.find('pitch') is None:continue
     pitches+=1;p=e.find('pitch');pitch=p.findtext('step')+p.findtext('alter','0')+'/'+p.findtext('octave');key=(voice,pitch);types=[t.get('type') for t in e.findall('tie')];when=absolute+onset
     if 'stop' in types:
      previous=active.pop(key,None)
      if previous is None:tie_issues.append([pid,m,voice,pitch,'stop without start'])
      elif previous[0]!=when:tie_issues.append([pid,m,voice,pitch,'tie timing mismatch',previous[1],str(previous[0]),str(when)])
     elif key in active:
      prev=active.pop(key);tie_issues.append([pid,m,voice,pitch,'previous tie has no stop',prev[1]])
     if 'start' in types:active[key]=(when+dur,m)
   if peak!=length:issues.append([pid,m,'bar extent',str(peak),str(length)])
   absolute+=length
  for (voice,pitch),(end,m) in active.items():tie_issues.append([pid,m,voice,pitch,'start without stop'])
 playback_only=sum(n.get('id','').startswith('playback-dead-gt-') for n in root.findall('.//note'))
 result={'file':filename,'parts':len(root.findall('part')),'measures':measure_counts[0],'all_parts_same_length':len(set(measure_counts))==1,'pitched_noteheads':pitches,'playback_only_notes':playback_only,'source_pitched_noteheads':pitches-playback_only,'rest_events':rests,'forward_spans':forwards,'structure_issues':issues,'tie_audit_flags':tie_issues}
 results.append(result)
 print(filename,'bars',result['measures'],'noteheads',pitches,'structure issues',len(issues),'tie flags',len(tie_issues))
 if issues:print(issues[:12])
 print('tie examples',tie_issues[:12])
record=ROOT/'转录工程'/'校对'/'检查结果.json'
reports=json.loads(record.read_text());reports['musicxml_structure']=results
record.write_text(json.dumps(reports,ensure_ascii=False,indent=2))
assert all(not r['structure_issues'] and r['all_parts_same_length'] for r in results)
