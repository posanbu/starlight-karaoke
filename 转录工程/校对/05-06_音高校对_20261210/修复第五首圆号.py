"""Source-verified horn pitches, PDF149 / printed148, m323–324.

Written pitches: m323 Bb4+D5; m324 A4+C#5. Both F-horn groups.
Only these pitches, their spelling/accidentals and the matching rebuild literals
are changed. Current files are guarded against concurrent edits.
"""
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import xml.etree.ElementTree as E
import hashlib, json, re, copy

BASE=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
xp=BASE/'中间产物/MusicXML/05_utsukushiki-hito_管弦总谱.musicxml'
np=BASE/'成品/05_utsukushiki-hito_管弦总谱.mscz'
sp=BASE/'中间产物/并行转录_20261210/最终源码快照/fifth_winds.py'
hashes={str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (xp,np,sp)}
assert hashes[str(xp.relative_to(BASE))]=='7ab4c9d102e55d50bf18f495a72f3c714173f70b75383f68cde506d341df8601'
octave_log=json.loads((OUT/'第五首八度修正记录.json').read_text())
assert hashes[str(np.relative_to(BASE))]==octave_log['after_sha256']
source=sp.read_text()
old="('G4+D5','Bb4+E5','B4+D5')"
new="('G4+D5','Bb4+D5','A4+C#5')"
assert source.count(old)==2
with ZipFile(OUT/'第五首圆号修正前.zip','x',compression=8) as z:
    for p in (xp,np,sp):z.write(p,p.relative_to(BASE))
xt=E.parse(xp)
with ZipFile(np) as z:
    entry=next(n for n in z.namelist() if n.endswith('.mscx'))
    nr=E.fromstring(z.read(entry))
    old_native=E.tostring(nr)
    entries=[(i,z.read(i.filename)) for i in z.infolist()]
    zip_comment=z.comment
mapping={323:{'E5':'D5'},324:{'B4':'A4','D5':'C#5'}}
changes=[]
def pitch_name(p):
    return p.findtext('step')+{-1:'b',0:'',1:'#'}[int(p.findtext('alter','0'))]+p.findtext('octave')
def parts(name):
    s,a,o=re.fullmatch(r'([A-G])([#b]?)(\d)',name).groups()
    return s,{'':0,'#':1,'b':-1}[a],int(o)
def midi(name):
    s,a,o=parts(name);return 12*(o+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[s]+a
def tpc(name):
    s,a,_=parts(name);return dict(C=14,D=16,E=18,F=13,G=15,A=17,B=19)[s]+7*a
for pid,staff_index in [('hn12',8),('hn34',9)]:
    xb=xt.find(f"part[@id='{pid}']").findall('measure')
    nb=[b for b in nr.findall('Score/Staff')[staff_index].findall('Measure') if b.find('multiMeasureRest') is None]
    for m,replacements in mapping.items():
        xn=[n for n in xb[m-1].findall('note') if n.find('pitch') is not None]
        nn=nb[m-1].findall('.//Chord/Note')
        assert len(xn)==len(nn)
        for x,n in zip(xn,nn):
            before=pitch_name(x.find('pitch'))
            assert int(n.findtext('pitch'))==midi(before)-7
            assert int(n.findtext('tpc2'))==tpc(before)
            if before not in replacements:continue
            after=replacements[before];s,a,o=parts(after)
            p=x.find('pitch');p.find('step').text=s;p.find('octave').text=str(o)
            alt=p.find('alter')
            if alt is not None:p.remove(alt)
            if a:alt=E.Element('alter');alt.text=str(a);p.insert(1,alt)
            for acc in x.findall('accidental'):x.remove(acc)
            if a:
                acc=E.Element('accidental');acc.text='sharp' if a==1 else 'flat'
                ix=list(x).index(x.find('type'))+1
                x.insert(ix,acc)
            n.find('pitch').text=str(midi(after)-7)
            n.find('tpc').text=str(tpc(after)-1)
            n.find('tpc2').text=str(tpc(after))
            for acc in n.findall('Accidental'):n.remove(acc)
            changes.append({'part':pid,'measure':m,'old_written':before,'source_written':after,'source_pdf_page':149})
assert len(changes)==10
# Non-target staves, instruments, styles and all non-score archive entries stay intact.
old=E.fromstring(old_native)
assert E.tostring(nr.find('Score/Part'))==E.tostring(old.find('Score/Part'))
for i,(a,b) in enumerate(zip(nr.findall('Score/Staff'),old.findall('Score/Staff'))):
    if i not in (8,9):assert E.tostring(a)==E.tostring(b)
    else:
        aa=[m for m in a.findall('Measure') if m.find('multiMeasureRest') is None]
        bb=[m for m in b.findall('Measure') if m.find('multiMeasureRest') is None]
        for m,(x,y) in enumerate(zip(aa,bb),1):
            if m not in mapping:assert E.tostring(x)==E.tostring(y)
for p in (xp,np,sp):assert hashlib.sha256(p.read_bytes()).hexdigest()==hashes[str(p.relative_to(BASE))]
xt.write(xp,encoding='utf-8',xml_declaration=True)
tmp=np.with_suffix('.audit-tmp.mscz')
with ZipFile(tmp,'w') as z:
    z.comment=zip_comment
    for info,data in entries:z.writestr(info,E.tostring(nr,encoding='utf-8',xml_declaration=True) if info.filename==entry else data)
with ZipFile(tmp) as z:assert z.testzip() is None
tmp.replace(np)
sp.write_text(source.replace("('G4+D5','Bb4+E5','B4+D5')","('G4+D5','Bb4+D5','A4+C#5')"))
(OUT/'第五首圆号修正记录.json').write_text(json.dumps({'before_sha256':hashes,'changes':changes,'after_sha256':{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (xp,np,sp)}},ensure_ascii=False,indent=2))
print('Corrected 10 noteheads in both XML and native score; matching rebuild literals updated.')
