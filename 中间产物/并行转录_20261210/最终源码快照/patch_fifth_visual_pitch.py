"""Apply source-image-verified pitch corrections; preserve score structure and vocals."""
from pathlib import Path
from collections import defaultdict
from zipfile import ZipFile
from xml.etree import ElementTree as E
import copy,json,re,hashlib
BASE=Path(__file__).resolve().parents[3]
AUDIT=BASE/'转录工程/校对/05-06_音高校对_20261210'
MANIFEST=AUDIT/'第五首续校记录.json'
NATURAL={'C':14,'D':16,'E':18,'F':13,'G':15,'A':17,'B':19}
SEMITONE=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
ACC={-2:'flat-flat',-1:'flat',0:'natural',1:'sharp',2:'double-sharp'}
def parse(s):
 a,b,c=re.fullmatch(r'([A-G])([b#]*)(\d+)',s).groups()
 return a,b.count('#')-b.count('b'),int(c)
def pitch_name(n):
 p=n.find('pitch');a=int(p.findtext('alter','0'))
 return p.findtext('step')+('b'*-a if a<0 else '#'*a)+p.findtext('octave')
def midi(s):
 st,al,oc=parse(s);return 12*(oc+1)+SEMITONE[st]+al
def tpc(s):
 st,al,oc=parse(s);return NATURAL[st]+7*al

def repair_xml(root, changes=None):
 full_replay=changes is None
 changes=changes if changes is not None else json.loads(MANIFEST.read_text())['findings']
 grouped=defaultdict(dict)
 for f in changes:
  assert f['part'] not in ('vo1','vo2')
  grouped[f['part'],f['bar']][f['note_index']]=f
 applied=[]
 for part in root.findall('part'):
  key=0
  for bar in part.findall('measure'):
   k=bar.findtext('attributes/key/fifths')
   if k is not None:key=int(k)
   fixes=grouped.get((part.get('id'),int(bar.get('number'))))
   if not fixes:continue
   key_alter={s:0 for s in 'CDEFGAB'}
   for s in ('FCGDAEB'[:key] if key>0 else 'BEADGCF'[:-key]):key_alter[s]=1 if key>0 else -1
   state={};ni=0
   for note in bar.findall('note'):
    if note.find('pitch') is None:continue
    f=fixes.get(ni)
    if f:
     before=pitch_name(note);assert before in (f['before'],f['after']),(f,before)
     st,al,oc=parse(f['after']);p=note.find('pitch')
     p.find('step').text=st
     a=p.find('alter')
     if al:
      if a is None:a=E.Element('alter');p.insert(1,a)
      a.text=str(al)
     elif a is not None:p.remove(a)
     p.find('octave').text=str(oc)
     for a in note.findall('accidental'):note.remove(a)
     desired=f.get('explicit_accidental')
     if desired is None and al!=state.get((st,oc),key_alter[st]) and note.find("tie[@type='stop']") is None:desired=ACC[al]
     if desired:
      a=E.Element('accidental');a.text=desired
      index=next((j for j,e in enumerate(note) if e.tag in ('time-modification','stem','notehead','notehead-text','staff','beam','notations','lyric','play','listen')),len(note))
      note.insert(index,a)
     applied.append(dict(f,previous=before,accidental=desired))
    st,al,oc=parse(pitch_name(note));state[st,oc]=al;ni+=1
   assert max(fixes)<ni
 if full_replay:
  from patch_fifth_structure import repair_xml_structure
  repair_xml_structure(root)
 return applied

def repair_native(root, original_xml, changes):
 mapping={};offset=0
 for p,np in zip(original_xml.findall('part'),root.findall('Score/Part')):
  count=len(np.findall('Staff'));mapping[p.get('id')]=root.findall('Score/Staff')[offset:offset+count];offset+=count
 log=[]
 grouped=defaultdict(list)
 for f in changes:grouped[f['part'],f['bar']].append(f)
 for (pid,m),fixes in grouped.items():
  part=original_xml.find(f"part[@id='{pid}']");tr=0
  for bar in part.findall('measure')[:m]:
   for e in bar.findall('attributes/transpose'):tr=int(e.findtext('chromatic','0'))+12*int(e.findtext('octave-change','0'))
  bar=part.findall('measure')[m-1]
  # Current verified changes are all in single-staff, single-voice parts.
  assert len(mapping[pid])==1
  nb=[b for b in mapping[pid][0].findall('Measure') if b.find('multiMeasureRest') is None][m-1]
  nch=nb.findall('./voice/Chord');xch=[];flat=[]
  for n in bar.findall('note'):
   if n.find('pitch') is None:continue
   if n.find('chord') is None:xch.append([])
   xch[-1].append(n);flat.append((len(xch)-1,n))
  assert len(xch)==len(nch),(pid,m,len(xch),len(nch))
  for f in fixes:
   ci,xn=flat[f['note_index']];old=f['before'];new=f['after']
   assert pitch_name(xn)==old,(f,pitch_name(xn))
   candidates=[n for n in nch[ci].findall('Note') if int(n.findtext('pitch'))==midi(old)+tr]
   assert len(candidates)==1,(f,len(candidates))
   n=candidates[0];old_tpc=int(n.findtext('tpc'));old_tpc2=n.findtext('tpc2')
   delta=tpc(new)-tpc(old)
   n.find('pitch').text=str(midi(new)+tr)
   n.find('tpc').text=str(old_tpc+delta)
   if old_tpc2 is not None:n.find('tpc2').text=str(int(old_tpc2)+delta)
   for a in n.findall('Accidental'):n.remove(a)
   acc=f.get('explicit_accidental')
   if acc:
    a=E.Element('Accidental');E.SubElement(a,'subtype').text='accidental'+acc.capitalize();n.insert(1,a)
   log.append(dict(f,eid=n.findtext('eid'),native_pitch_before=midi(old)+tr,native_pitch_after=midi(new)+tr))
 return log

if __name__=='__main__':
 xp=BASE/'中间产物/MusicXML/05_utsukushiki-hito_管弦总谱.musicxml';np=BASE/'成品/05_utsukushiki-hito_管弦总谱.mscz'
 d=json.loads(MANIFEST.read_text());changes=[f for f in d['findings'] if not f.get('applied')]
 if not changes:print('No pending corrections.');raise SystemExit()
 expected=json.loads((AUDIT/'第五首当前成品指纹.json').read_text())
 for p in [xp,np]:assert hashlib.sha256(p.read_bytes()).hexdigest()==expected[str(p.relative_to(BASE))]
 backup=AUDIT/f'第五首续校前_{len(d["findings"])}音快照.zip'
 assert not backup.exists()
 with ZipFile(backup,'w') as z:
  for p in [xp,np]:z.writestr(str(p.relative_to(BASE)),p.read_bytes())
 xt=E.parse(xp);xr=xt.getroot();original=copy.deepcopy(xr)
 with ZipFile(np) as z:
  infos=z.infolist();entries={i.filename:z.read(i.filename) for i in infos}
 name=next(n for n in entries if n.endswith('.mscx'));nr=E.fromstring(entries[name])
 native_log=repair_native(nr,original,changes);xml_log=repair_xml(xr,changes)
 from patch_fifth_structure import repair_xml_structure,repair_native_structure
 xml_structural=repair_xml_structure(xr);native_structural=repair_native_structure(nr)
 assert xml_structural==native_structural
 assert all(E.tostring(original.find(f"part[@id='{pid}']"))==E.tostring(xr.find(f"part[@id='{pid}']")) for pid in ['vo1','vo2'])
 outxml=xp.with_suffix('.pending.musicxml');outnative=np.with_suffix('.pending.mscz')
 E.indent(xt,space='  ');xt.write(outxml,encoding='utf-8',xml_declaration=True)
 entries[name]=E.tostring(nr,encoding='utf-8',xml_declaration=True)
 with ZipFile(outnative,'w') as z:
  for i in infos:z.writestr(i,entries[i.filename])
 outxml.replace(xp);outnative.replace(np)
 for f in changes:f['applied']=True
 for key in ('rest_fixes','chord_fixes'):
  for f in d.get(key,[]):f['applied']=True
 MANIFEST.write_text(json.dumps(d,ensure_ascii=False,indent=2))
 (AUDIT/f'第五首续校应用_{len(d["findings"])}音.json').write_text(json.dumps({'xml':xml_log,'native':native_log,'structural':xml_structural},ensure_ascii=False,indent=2))
 (AUDIT/'第五首当前成品指纹.json').write_text(json.dumps({str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [np,xp]},ensure_ascii=False,indent=2))
 print('Applied',len(changes),'source-verified notehead corrections to XML and MSCZ.')
