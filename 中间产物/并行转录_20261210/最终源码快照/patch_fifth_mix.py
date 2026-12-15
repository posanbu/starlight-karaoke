"""Patch only two mixed parts; use the exact MusicXML imported into SOURCE."""
import argparse,copy,re,xml.etree.ElementTree as E
from pathlib import Path
from zipfile import ZipFile
a=argparse.ArgumentParser()
for field in ('source','xml','output'):a.add_argument(field,type=Path)
q=a.parse_args(); assert q.source.resolve()!=q.output.resolve()
xml=E.parse(q.xml)
maps={'bells':{1:'tubular-bells',93:'snare-drum',121:'tubular-bells'},
      'xy':{1:'glockenspiel',88:'tam-tam',100:'xylophone',115:'glockenspiel',121:'tam-tam',167:'glockenspiel',189:'tam-tam'}}
meta={'tubular-bells':('Tubular Bells',14,0), 'glockenspiel':('Glockenspiel',9,2),
      'xylophone':('Xylophone',13,1),'snare-drum':('Snare Drum',38,None),'tam-tam':('Tam-tam',52,None)}
def tag(el,k,v):
 x=el.find(k)
 if x is None:x=E.SubElement(el,k)
 x.text=str(v)
with ZipFile(q.source) as zi:
 entry=next(x for x in zi.namelist() if x.endswith('.mscx'))
 root=E.fromstring(zi.read(entry));score=root.find('Score');staves=score.findall('Staff')
 idx=0;seen=set()
 for p in score.findall('Part'):
  staff_count=len(p.findall('Staff')); name=p.findtext('trackName','')
  pid='bells' if name.startswith('Tubular Bells / Snare') else 'xy' if name.startswith('Glockenspiel / Xylophone') else None
  pos=idx; idx+=staff_count
  if not pid:continue
  seen.add(pid);srcbars=xml.findall(f"part[@id='{pid}']/measure");bars=staves[pos].findall('Measure'); assert len(bars)==len(srcbars)
  old=p.find('Instrument');drums={int(x.get('pitch')):copy.deepcopy(x) for x in old.findall('Drum')}
  for el in [old]+[i for bar in bars for i in bar.findall('.//InstrumentChange/Instrument')]:
   for x in el.findall('Drum'):drums[int(x.get('pitch'))]=copy.deepcopy(x)
  def make(kind,base=False):
   label,number,octs=meta[kind]
   inst=E.Element('Instrument',id=kind)
   tag(inst,'longName',name if base else label);tag(inst,'shortName',old.findtext('shortName') if base else label)
   tag(inst,'trackName',label);tag(inst,'instrumentId',('unpitched-percussion.' if octs is None else 'pitched-percussion.')+kind)
   if octs:tag(inst,'transposeChromatic',12*octs);tag(inst,'transposeDiatonic',7*octs)
   if octs is None:
    tag(inst,'useDrumset',1)
    if number in drums:d=copy.deepcopy(drums[number]);tag(d,'name',label)
    else:
     d=E.Element('Drum',pitch=str(number))
     for k,v in [('head','normal'),('line',0),('voice',0),('name',label),('stem',1)]:tag(d,k,v)
    inst.append(d)
   tag(inst,'concertClef','PERC' if octs is None else 'G'+('15ma' if octs==2 else '8va' if octs==1 else ''))
   tag(inst,'transposingClef','PERC' if octs is None else 'G')
   c=E.SubElement(inst,'Channel');E.SubElement(c,'program',value=str(0 if octs is None else number))
   return inst
  p.remove(old);p.append(make(maps[pid][1],True))
  s=p.find('Staff/StaffType');s.clear();s.set('group','pitched');tag(s,'name','stdNormal')
  counts={}
  for m,(bar,src) in enumerate(zip(bars,srcbars),1):
   for voice in bar.findall('voice'):
    for ch in voice.findall('InstrumentChange'):voice.remove(ch)
   if m in maps[pid]:kind=maps[pid][m]
   label,number,octs=meta[kind]
   if m in maps[pid] and m>1:
    v=bar.find('voice');ch=E.Element('InstrumentChange');ch.append(make(kind));tag(ch,'text',label)
    for x in v.findall('StaffText'):
     vtext=x.findtext('text','').lower()
     if vtext in (label.lower(),'glock.','t-tam','t.bells'):v.remove(x)
    v.insert(0,ch)
   notes=bar.findall('.//Chord/Note');srcnotes=[n for n in src.findall('note') if n.find('pitch') is not None or n.find('unpitched') is not None]
   assert len(notes)==len(srcnotes),(pid,m,len(notes),len(srcnotes))
   for n,x in zip(notes,srcnotes):
    pn=x.find('pitch')
    if pn is None:
     assert octs is None,(pid,m,kind)
     midi=number
    else:
     assert octs is not None,(pid,m,kind)
     midi=(int(pn.findtext('octave'))+1+octs)*12+'C D EF G A B'.index(pn.findtext('step'))+int(pn.findtext('alter','0'))
    tag(n,'pitch',midi);counts[kind]=counts.get(kind,0)+1
  print(pid,counts)
 assert seen==set(maps),seen
 with ZipFile(q.output,'x',compression=8) as zo:
  for k in zi.namelist():zo.writestr(k,E.tostring(root,encoding='UTF-8',xml_declaration=True) if k==entry else zi.read(k))
