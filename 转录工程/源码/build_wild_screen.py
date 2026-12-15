"""Manually read from the supplied scan. No OMR/OCR is used.
All pitches are WRITTEN pitches. Transposition is encoded separately.
Source PDF pages 5–29 (printed pp. 4–28), all 149 measures.
"""
import re, copy, json, zipfile
from pathlib import Path
from fractions import Fraction
import xml.etree.ElementTree as X
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'中间产物'/'重建输出'
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True)
N=149
# id, name, abbreviation, clefs, key, GM program (1-based), transposition
PARTS=[
('pic','Piccolo','Picc.',['G2'],-3,73,(0,0,1)),
('fl','Flute','Fl.',['G2'],-3,74,None),
('ob','Oboe 1,2','Ob.1,2',['G2'],-3,69,None),
('cl','Clarinet 1,2 in B♭','Cl.1,2',['G2'],-1,72,(-1,-2,0)),
('hn12','Horn 1,2 in F','Hrn.1,2',['G2'],-2,61,(-4,-7,0)),
('hn34','Horn 3,4 in F','Hrn.3,4',['G2'],-2,61,(-4,-7,0)),
]
# insert bassoons before horns
PARTS.insert(4,('bs','Bassoon 1,2','Bsn.1,2',['F4'],-3,71,None))
PARTS += [
('tr1','Trumpet 1 in B♭','Trp.1',['G2'],-1,57,(-1,-2,0)),
('tr23','Trumpet 2,3 in B♭','Trp.2,3',['G2'],-1,57,(-1,-2,0)),
('tb','Trombone 1,2','Trb.1,2',['F4'],-3,58,None),
('bt','Bass Trombone','B.Trb.',['F4'],-3,58,None),
('tu','Tuba','Tub.',['F4'],-3,59,None),
('ti','Timpani','Timp.',['F4'],0,48,None),
('bd','Bass Drum','B.D.',['percussion'],None,117,None),
('cy','Crash Cymbals / Suspended Cymbal / Tam-tam','C.Cyms.',['percussion'],None,120,None),
('tam','Tam-tam / Snare Drum / Congas','T-tam',['percussion'],None,119,None),
('xy','Tubular Bells / Xylophone','Xylo.',['G2'],-3,15,None),
('hp','Harp','Hp.',['G2','F4'],-3,47,None),
('pf','Piano','Pf.',['G2','F4'],-3,1,None),
('gt','Electric Guitar','E.Gt.',['G2'],-3,30,(0,0,-1)),
('vo','Vocal（大場 なな）','Vo.',['G2'],-3,54,None),
('v1','Violin I','Vln.I',['G2'],-3,49,None),
('v2','Violin II','Vln.II',['G2'],-3,49,None),
('va','Viola','Vla.',['C3'],-3,49,None),
('vc','Violoncello','Vc.',['F4'],-3,49,None),
('cb','Contrabass','Cb.',['F4'],-3,49,(0,0,-1))]
DUR={'w':16,'h':8,'q':4,'e':2,'s':1,'t':Fraction(1,2)}
TYPE={'w':'whole','h':'half','q':'quarter','e':'eighth','s':'16th','t':'32nd'}
data={p[0]:{m:{st:[] for st in range(1,len(p[3])+1)} for m in range(1,N+1)} for p in PARTS}
def seq(s):
    out=[]
    for token in s.split():
        pitch,rhythm,*flags=token.split(':'); dotted=rhythm.endswith('.'); r=rhythm.rstrip('.')
        e={'pitch':pitch,'type':TYPE[r],'dur':DUR[r]*(Fraction(3,2) if dotted else 1),'dot':dotted}
        for f in flags:
            if f in ('st','ten','acc'):
                e['art']={'st':'staccato','ten':'tenuto','acc':'accent'}[f]
                e.setdefault('articulations',[]).append(e['art'])
            elif f=='tr':e['trem']=3
            elif f=='ts':e['tie_start']=True
            elif f=='te':e['tie_stop']=True
            elif f=='ls':e['let_ring']=True
            elif f=='ss':e['slur_start']=True
            elif f=='se':e['slur_stop']=True
            elif f=='stop':e['stopped']=True
            elif f=='gr':e['grace']=True
            elif f=='slash':e['slash']=True
            else:raise ValueError(f)
        out.append(e)
    return out
def put(p,m,s,st=1):data[p][m][st]=seq(s) if isinstance(s,str) else copy.deepcopy(s)
def direction(p,m,kind,value,offset=0,st=1):
    data[p][m][st].append({'direction':kind,'value':value,'offset':Fraction(offset)})
def dynamics(p,m,d,offset=0,st=1):direction(p,m,'dynamics',d,offset,st)
def words(p,m,t,offset=0,st=1):direction(p,m,'words',t,offset,st)
def wedge(p,m,kind,offset=0,st=1):direction(p,m,'wedge',kind,offset,st)
# Every omitted staff in these source systems is silent. Full-bar rests
# are materialized only within the explicitly transcribed 1–24 range.
# Opening drone, m. 1–4: G4 / C4 / G3 / C3 / C3, not unison.
for p,pitch in [('v1','G4'),('v2','C4'),('va','G3'),('vc','C3'),('cb','C3')]:
    for m in range(1,5):put(p,m,f'{pitch}:w:tr'+(':ts' if m in (1,3) else ':te'))
    dynamics(p,1,'mp'); wedge(p,1,'crescendo');wedge(p,3,'stop');dynamics(p,3,'f')
# Repeated woodwind and string figures, source mm. 5–12.
mel='r:e C5:e:st C5:s:ss Db5:s C5:e:se:st r:e C5:e:st C5:s:ss Db5:s C5:e:se:st'
ob='r:e G4+C5:e:st G4+C5:s:ss Ab4+Db5:s G4+C5:e:se:st r:e G4+C5:e:st G4+C5:s:ss Ab4+Db5:s G4+C5:e:se:st'
cl='r:e A4+D5:e:st A4+D5:s:ss Bb4+Eb5:s A4+D5:e:se:st r:e A4+D5:e:st A4+D5:s:ss Bb4+Eb5:s A4+D5:e:se:st'
bs='C2:e.:acc C3:s r:e C3:e:st r:e C3:e:st C3:s:ss Db3:s C3:e:se:st'
v2='r:e G4:e:st G4:s:ss Ab4:s G4:e:se:st r:e G4:e:st G4:s:ss Ab4:s G4:e:se:st'
va='C4+G4:e.:acc C4+G4:s r:q r:q r:q'
bt='C2:e.:acc C3:s r:e C3:e:st r:h'
tu='C2:e:acc r:e r:q r:h';cb='C3:e:acc r:e r:q r:h'
for m in range(5,13):
    for p,s in [('fl',mel),('ob',ob),('cl',cl),('bs',bs),('v1',mel),('v2',v2),('va',va),('vc',bs),('bt',bt),('tu',tu),('cb',cb)]:put(p,m,s)
for p in ['fl','ob','cl','bs','v1','v2','va','vc','bt','tu','cb']:dynamics(p,5,'f')
words('bs',5,'a2');words('va',5,'div.')
# Run at mm. 8 and 12: C–Db–E(nat)–F–G–F–E–Db; lower partner G–Ab–B(nat)…
run1='C5:s:ss Db5:s E5:s F5:s:se G5:s:ss F5:s E5:s Db5:s:se'
runob='G4+C5:s:ss Ab4+Db5:s B4+E5:s C5+F5:s:se D5+G5:s:ss C5+F5:s B4+E5:s Ab4+Db5:s:se'
runcl='A4+D5:s:ss Bb4+Eb5:s C#5+F#5:s D5+G5:s:se E5+A5:s:ss D5+G5:s C#5+F#5:s Bb4+Eb5:s:se'
runbs='C3:s:ss Db3:s E3:s F3:s:se G3:s:ss F3:s E3:s Db3:s:se'
runv2='G4:s:ss Ab4:s B4:s C5:s:se D5:s:ss C5:s B4:s Ab4:s:se'
runva='C4:s:ss Db4:s E4:s F4:s:se G4:s:ss F4:s E4:s Db4:s:se'
for m in (8,12):
    for p,base,run in [('fl',mel,run1),('ob',ob,runob),('cl',cl,runcl),('bs',bs,runbs),('v1',mel,run1),('v2',v2,runv2),('vc',bs,runbs)]:
        # First two beats = 5 events for winds/violins; 4 for bassoons/celli.
        n=4 if p in ('bs','vc') else 5
        put(p,m,seq(' '.join(base.split()[:n]))+seq(run))
    put('va',m,seq('C4+G4:e.:acc C4+G4:s r:q')+seq(runva));words('va',m,'unis.',8)
words('va',9,'div.')
def octave_up(es):
    es=copy.deepcopy(es)
    for e in es:
        if 'pitch' in e:e['pitch']=re.sub(r'(\d)',lambda x:str(int(x[1])+1),e['pitch'])
    return es
for m in range(9,13):put('fl',m,octave_up(data['fl'][m][1]))
for m in (11,12):put('pic',m,copy.deepcopy(data['fl'][m][1]))
dynamics('pic',11,'f')
# Percussion: measured rests and let-ring instructions are distinct.
for m in (1,5,9,15,23):
    put('ti',m,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',m,'f')
for m in (1,5,23):put('bd',m,'u:q'+(':ls' if m==1 else '')+' r:q r:h');dynamics('bd',m,'f')
for m in (4,8):
    put('bd',m,'u:w:tr');dynamics('bd',m,'p');wedge('bd',m,'crescendo');wedge('bd',m+1,'stop');dynamics('bd',m+1,'f')
for m in (5,9,23):put('cy',m,'u:q:ls r:q r:h');dynamics('cy',m,'f' if m==23 else 'mf')
words('cy',5,'Crash Cymbals')
for m in (1,15,23):put('tam',m,'u:w:ls');dynamics('tam',m,'f')
words('tam',1,'Tam-tam')
for m in (1,3):put('xy',m,'r:h C5:h:ls')
dynamics('xy',1,'f',8);words('xy',1,'Tubular Bells',8)
for m in range(9,13):put('xy',m,mel if m!=12 else seq(' '.join(mel.split()[:5]))+seq(run1))
words('xy',9,'Xylophone');dynamics('xy',9,'f')
for p in ('hn12','hn34'):
    for m in (9,23):
        put(p,m,'G4+D5:w:stop');words(p,m,'gestopft');dynamics(p,m,'f');wedge(p,m,'diminuendo');wedge(p,m,'stop',16);dynamics(p,m,'p',16)
# Guitar chord-rhythm slashes: their display position is not a sounding pitch.
for m in (1,2,3):put('gt',m,'slash:w'+(':te' if m>1 else '')+(':ts' if m<3 else ''))
direction('gt',1,'harmony','C5')
put('gt',4,'slash:w');data['gt'][4][1][0].update(display='G6',scratch=True,gliss_start=True);words('gt',4,'Pick Scratch')
for m in range(5,13):put('gt',m,'slash:e. slash:s r:q r:h')
data['gt'][5][1][0]['gliss_stop']=True
for m in (8,12):
    put('gt',m,'slash:e. slash:s r:q r:e slash:e slash:q');direction('gt',m,'harmony','Db5',12)
for m in (9,10):direction('gt',m,'harmony','C5')
# Further source-page entries are filled below; the exported checkpoint
# is deliberately limited until every staff on the next page is entered.
CHECKPOINT=12
# ---- 原录入段：extend_24.py ----
# Entries read visually from printed p. 7 / PDF p. 8.
# This file is executed in the serializer's namespace.
for m in range(15,25):
    put('vc',m,' '.join(['C2+G2:e']*8))
    put('cb',m,'C3:e:acc C3:e:acc C3:e:acc r:e r:h')
for m in (18,22):put('cb',m,'C3:e:acc r:e r:q r:h')
for p in ('v1','v2','va','vc','cb'):dynamics(p,15,'f')
words('vc',15,'non div.');words('vc',15,'non legato');words('cb',15,'marc.')
phrases={
'v1': ['C4:e:ten r:e G4:e:ten G4:e:ten G4:e:ten F4:e:ten G4:e:ten Ab4:e:ten',
'G4:e:ten r:e G4:e:ten G4:e:ten G4:e:ten F4:e:ten G4:e:ten Ab4:e:ten',
'G4:q:ten E4:q:ten F4:e:ten E4:e:ten Db4:q:ten',
'C4:q:ten G4:e:ten G4:e:ten G4:e:ten F4:e:ten G4:e:ten Ab4:e:ten',
'G4:q:ten C5:q:ten B4:q:ten G4:q:ten',
'Ab4:e:ten F#4:e:ten G4:e:ten Eb4:e:ten D4:e:ten C4:e:ten B3:q:ten',
'C5:q:acc G5:e:ten G5:e:ten G5:e:ten F5:e:ten G5:e:ten Ab5:e:ten',
'G5:e:ten r:e G5:e:ten G5:e:ten G5:e:ten F5:e:ten G5:e:ten Ab5:e:ten'],
'v2':['G3:e:ten r:e C4:e:ten C4:e:ten C4:e:ten Bb3:e:ten C4:e:ten Db4:e:ten',
'C4:e:ten r:e C4:e:ten C4:e:ten C4:e:ten Bb3:e:ten C4:e:ten Db4:e:ten',
'C4:q:ten G3:q:ten Ab3:e:ten G3:e:ten Db4:q:ten',
'G3:q:ten C4:e:ten C4:e:ten C4:e:ten Bb3:e:ten C4:e:ten Db4:e:ten',
'C4:q:ten F4:q:ten E4:q:ten C4:q:ten',
'Db4:e:ten B3:e:ten C4:e:ten G3:e:ten D4:e:ten C4:e:ten Bb3:q:ten',
'G4:q:acc C5:e:ten C5:e:ten C5:e:ten Bb4:e:ten C5:e:ten Db5:e:ten',
'C5:e:ten r:e C5:e:ten C5:e:ten C5:e:ten Bb4:e:ten C5:e:ten Db5:e:ten'],
'va':['C3:e:ten r:e G3:e:ten G3:e:ten G3:e:ten F3:e:ten G3:e:ten Ab3:e:ten',
'G3:e:ten r:e G3:e:ten G3:e:ten G3:e:ten F3:e:ten G3:e:ten Ab3:e:ten',
'G3:q:ten Eb3:q:ten Ab3:e:ten G3:e:ten F3:q:ten',
'C3:q:ten G3:e:ten G3:e:ten G3:e:ten F3:e:ten G3:e:ten Ab3:e:ten',
'G3:q:ten C4:q:ten B3:q:ten G3:q:ten',
'Ab3:e:ten F#3:e:ten G3:e:ten Eb3:e:ten G3:e:ten F3:e:ten E3:q:ten',
'C4:q:acc G4:e:ten G4:e:ten G4:e:ten F4:e:ten G4:e:ten Ab4:e:ten',
'G4:e:ten r:e G4:e:ten G4:e:ten G4:e:ten F4:e:ten G4:e:ten Ab4:e:ten'],
'gt':['G4+C5:q C5+G5:e C5+G5:e C5+G5:e Bb4+F5:e C5+G5:e Db5+Ab5:e',
'C5+G5:e r:e C5+G5:e C5+G5:e C5+G5:e Bb4+F5:e C5+G5:e Db5+Ab5:e',
'C5+G5:q G4+Eb5:q Ab4+F5:e G4+Eb5:e F4+Db5:q',
'E4+C5:q C5+G5:e C5+G5:e C5+G5:e Bb4+F5:e C5+G5:e Db5+Ab5:e',
'C5+G5:q F5+C6:q E5+B5:q C5+G5:q',
'Db5+Ab5:e B4+F#5:e C5+G5:e Ab4+Eb5:e G4+D5:e F4+C5:e E4+Bb4:q',
'G4+C5:q C5+G5:e C5+G5:e C5+G5:e Bb4+F5:e C5+G5:e Db5+Ab5:e',
'C5+G5:e r:e C5+G5:e C5+G5:e C5+G5:e Bb4+F5:e C5+G5:e Db5+Ab5:e']}
for p,ss in phrases.items():
    for m,j in [(15,0),(16,1),(17,1),(18,2),(19,3),(20,1),(21,4),(22,5),(23,6),(24,7)]:put(p,m,ss[j])
direction('gt',15,'harmony','C5');direction('gt',23,'harmony','C5');words('gt',22,'N.C.')
put('ob',23,'G4+C5:q:acc C5+G5:e:ten C5+G5:e:ten C5+G5:e:ten Bb4+F5:e:ten C5+G5:e:ten Db5+Ab5:e:ten')
put('ob',24,'C5+G5:e:ten r:e C5+G5:e:ten C5+G5:e:ten C5+G5:e:ten Bb4+F5:e:ten C5+G5:e:ten Db5+Ab5:e:ten')
put('cl',23,'A3+D4:q:acc D4+A4:e:ten D4+A4:e:ten D4+A4:e:ten C4+G4:e:ten D4+A4:e:ten Eb4+Bb4:e:ten')
put('cl',24,'D4+A4:e:ten r:e D4+A4:e:ten D4+A4:e:ten D4+A4:e:ten C4+G4:e:ten D4+A4:e:ten Eb4+Bb4:e:ten')
dynamics('ob',23,'f');dynamics('cl',23,'f')
# Source free glissando at m.13 has no complete metrical spelling.
# Keep seven written 32nds and final written quarter. The intervening
# unnotated time is an invisible forward, provisionally to beat 4.
# This is explicitly flagged for review rather than represented as a rest.
harp=seq('C3:t Db3:t E3:t F3:t G3:t Ab3:t B3:t')
harp[-1]['gliss_start']=True
harp.append({'forward':True,'dur':Fraction(17,2)})
harp+=seq('G6:q');harp[-1]['staff']=1;harp[-1]['gliss_stop']=True
put('hp',13,harp,2);words('hp',13,'gliss. [自由滑奏；终点节拍暂定第4拍，待核]',0,2);dynamics('hp',13,'f',0,2)
CHECKPOINT=24
# ---- 结束：extend_24.py ----

# ---- 原录入段：extend_40.py ----
# PDF pp.9–10 / printed pp.8–9. All entries read visually.
# mm.25–29, continuation of A'.
for p in ('v1','v2','va','gt','ob','cl'):
    put(p,25,[e for e in data[p][24][1] if 'pitch' in e])
for m in range(25,30):
    put('vc',m,' '.join(['C2+G2:e']*8));put('cb',m,'C3:e:acc C3:e:acc C3:e:acc r:e r:h')
put('cb',26,'C3:e:acc r:e r:q r:h')
for p,s in {
'v1':'G5:q:ten Eb5:q:ten F5:e:ten Eb5:e:ten Db5:q:ten',
'v2':'C5:q:ten G4:q:ten Ab4:e:ten G4:e:ten F4:q:ten',
'va':'G4:q:ten Eb4:q:ten F4:e:ten Eb4:e:ten Db4:q:ten',
'gt':'C5+G5:q G4+Eb5:q Ab4+F5:e G4+Eb5:e F4+Db5:q',
'ob':'C5+G5:q:ten G4+Eb5:q:ten Ab4+F5:e:ten G4+Eb5:e:ten F4+Db5:q:ten',
'cl':'D4+A4:q:ten A3+F4:q:ten Bb3+G4:e:ten A3+F4:e:ten G3+Eb4:q:ten',
'hn12':'G4+D5:q D4+Bb4:q:ten Eb4+C5:e:ten D4+Bb4:e:ten C4+Ab4:q:ten',
'hn34':'G4+D5:q D4+Bb4:q:ten Eb4+C5:e:ten D4+Bb4:e:ten C4+Ab4:q:ten'
}.items():put(p,26,s)
for p in ('hn12','hn34'):words(p,26,'open');dynamics(p,26,'f')
for p in ('v1','va','gt','ob','cl','v2'):
    put(p,27,[e for e in data[p][23][1] if 'pitch' in e])
    put(p,28,[e for e in data[p][24][1] if 'pitch' in e])
data['v2'][27][1][0]['pitch']='E4'
data['gt'][27][1][0]['pitch']='E4+C5'
data['ob'][27][1][0]['pitch']='E4+C5'
data['cl'][27][1][0]['pitch']='F#3+D4'
put('fl',27,'C6:q:acc G6:e:ten G6:e:ten G6:e:ten F6:e:ten G6:e:ten Ab6:e:ten');dynamics('fl',27,'f')
put('fl',28,'G6:e:ten r:e G6:e:ten G6:e:ten G6:e:ten F6:e:ten G6:e:ten Ab6:e:ten')
for p,s in {
'pic':'G5:q:ten C6:q:ten B5:q:ten G5:q:ten',
'fl':'C6:q:ten F6:q:ten E6:q:ten C6:q:ten',
'ob':'C5+G5:q:ten F5+C6:q:ten E5+B5:q:ten C5+G5:q:ten',
'cl':'D4+A4:q:ten G4+D5:q:ten F#4+C#5:q:ten D4+A4:q:ten',
'hn12':'F5+G5:w','hn34':'E5+F#5:w','tr1':'A5:w','tr23':'G5+Ab5:w',
'v1':'G5:q:ten C6:q:ten B5:q:ten G5:q:ten',
'v2':'C5:q:ten F5:q:ten E5:q:ten C5:q:ten',
'va':'G4:q:ten C5:q:ten B4:q:ten G4:q:ten',
'gt':'C5+G5:q F5+C6:q E5+B5:q C5+G5:q',
'xy':'G5:q C6:q B5:q G5:q'
}.items():put(p,29,s)
for p in ('pic','xy'):dynamics(p,29,'f')
for p in ('hn12','hn34','tr1','tr23'):
    dynamics(p,29,'mf');wedge(p,29,'crescendo');wedge(p,29,'stop',16);dynamics(p,29,'f',16)
for m,n in [(27,'C'),(28,'D'),(29,'E')]:
    for p,octv in [('tb',3),('bt',2),('tu',2)]:put(p,m,f'{n}{octv}:w:acc');dynamics(p,m,'sf')
words('tb',27,'a2');direction('gt',25,'harmony','C5');words('gt',29,'N.C.')
# Percussion punctuation.
for m in (27,39):
    put('ti',m,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',m,'f')
    put('bd',m,'u:q r:q r:h');dynamics('bd',m,'f')
    put('cy',m,'u:q:ls r:q r:h');dynamics('cy',m,'f')
    put('tam',m,'u:w:ls');dynamics('tam',m,'f')
put('bd',29,'u:w:tr');dynamics('bd',29,'p');wedge('bd',29,'crescendo');wedge('bd',29,'stop',16);dynamics('bd',29,'f',16)
# m.30 is ONE 7/4 bar. The dashed line after beat 4 is not a barline.
TIME_CHANGES={1:(4,4),30:(7,4),31:(4,4)}
for p,s in {
'v1':'Ab5:e:ten F#5:e:ten G5:e:ten Eb5:e:ten F5:e:ten D5:e:ten Eb5:e:ten C5:e:ten D5:e:ten C5:e:ten B4:q:ten C5:q:ten',
'v2':'Db5:e:ten B4:e:ten C5:e:ten G4:e:ten Ab4:e:ten F4:e:ten G4:e:ten Eb4:e:ten F4:e:ten Eb4:e:ten D4:q:ten Eb4:q:ten',
'va':'Ab4:e:ten F#4:e:ten G4:e:ten Eb4:e:ten F4:e:ten D4:e:ten Eb4:e:ten C4:e:ten D4:e:ten C4:e:ten B3:q:ten C4:q:ten',
'vc':'Db4:e:ten B3:e:ten C4:e:ten G3:e:ten Ab3:e:ten F3:e:ten G3:e:ten Eb3:e:ten F3:e:ten Eb3:e:ten D3:q:ten Eb3:q:ten',
'gt':'Db5+Ab5:e B4+F#5:e C5+G5:e G4+Eb5:e Ab4+F5:e F4+D5:e G4+Eb5:e Eb4+C5:e F4+D5:e Eb4+C5:e D4+B4:q Eb4+C5:q'
}.items():put(p,30,s)
for p in ('v1','v2','va','vc'):words(p,30,'marc.')
# Explicit rest spelling in the visible empty staves of this 7/4 bar.
for p in ('bs','hn12','hn34','tb','bt','tu','vo','cb'):put(p,30,'r:w r:q r:h')
# B: bassoon/cello octave jumps, bass pedal, and intermittent trombone entries.
low='C2:q:ss C3:e:se:st Db2:e:ts:ten Db2:e:te r:e r:q'
bass='C2:q r:e Db2:e:ts:ten Db2:e:te r:e r:q'
for m in (31,33,35,37):
    put('vc',m,low);put('cb',m,'C3:q:ss C4:e:se:st Db3:e:ts:ten Db3:e:te r:e r:q')
    for p in ('bt','tu'):put(p,m,bass)
    put('bs',m,low if m in (31,33) else 'C2+C3:q:ss C3+C4:e:se:st Db2+Db3:e:ts:ten Db2+Db3:e:te r:e r:q')
for p in ('bs','bt','tu','vc','cb'):dynamics(p,31,'f')
for m in (35,37):
    put('va',m,'C3:q:ss C4:e:se:st Db3:e:ts:ten Db3:e:te r:e r:q')
    put('tb',m,'C3:q r:e Db3:e:ts:ten Db3:e:te r:e r:q')
for p in ('va','tb'):dynamics(p,35,'f')
for p in ('hn12','hn34'):
    put(p,34,'Ab4+E5:w:stop');words(p,34,'gestopft');dynamics(p,34,'f');wedge(p,34,'diminuendo');wedge(p,34,'stop',16);dynamics(p,34,'p',16)
# Cymbal roll and harp glissando lead into B'.
put('cy',38,'u:w:tr:ls');words('cy',38,'Suspended Cymbal');dynamics('cy',38,'p');wedge('cy',38,'crescendo');wedge('cy',39,'stop')
h=seq('r:h C3:t Db3:t E3:t F3:t G3:t Ab3:t B3:t');h[-1]['gliss_start']=True
h.append({'forward':True,'dur':Fraction(9,2)})
put('hp',38,h,2);dynamics('hp',38,'f',8,2)
put('hp',39,'G6:q r:q r:h');data['hp'][39][1][0]['gliss_stop']=True
# B' first two bars, mm.39–40.
put('fl',39,'G4:e:ten r:e C5:e:ten C5:e:ten C5:e:ten Bb4:e:ten C5:e:ten Db5:e:ten')
put('fl',40,'C5:e:ten r:e C5:e:ten Bb4:e:ten C5:e:ten Db5:e:ten E5:e:ten F5:e:ten')
put('ob',39,'C4+G4:e:ten r:e G4+C5:e:ten G4+C5:e:ten G4+C5:e:ten F4+Bb4:e:ten G4+C5:e:ten Ab4+Db5:e:ten')
put('ob',40,'G4+C5:e:ten r:e G4+C5:e:ten F4+Bb4:e:ten G4+C5:e:ten Ab4+Db5:e:ten B4+E5:e:ten C5+F5:e:ten')
put('cl',39,'D4+A4:e:ten r:e A4+D5:e:ten A4+D5:e:ten A4+D5:e:ten G4+C5:e:ten A4+D5:e:ten Bb4+Eb5:e:ten')
put('cl',40,'A4+D5:e:ten r:e A4+D5:e:ten G4+C5:e:ten A4+D5:e:ten Bb4+Eb5:e:ten C#5+F#5:e:ten D5+G5:e:ten')
for p in ('fl','ob','cl'):dynamics(p,39,'f')
for m in (39,40):
    put('bs',m,' '.join(['C2+C3:e:acc r:e']*4))
    for p,pitch in [('v1','G4'),('v2','C4'),('va','C3+G3'),('vc','C2+G2')]:put(p,m,' '.join([pitch+':e']*8))
    put('cb',m,' '.join(['C3:e:acc r:e']*4))
for p in ('v1','v2','va','vc','cb'):dynamics(p,39,'mf')
for p in ('v1','v2','va','vc'):words(p,39,'non legato')
for p in ('va','vc'):words(p,39,'non div.')
CHECKPOINT=40
# ---- 结束：extend_40.py ----

# ---- 原录入段：extend_50.py ----
# PDF page 11 / printed page 10, mm.41–50.
for m in range(41,45):
    for p in ('bs','v1','v2','va','vc','cb'):put(p,m,[e for e in data[p][40][1] if 'pitch' in e])
phr={
'fl':{
41:'E5:q:ten C5:q:ten Db5:e:ten C5:e:ten B4:q:ten',
42:'C5:q:ten G4:e:ss Ab4:e:se Bb4:e:ten Ab4:e:ten G4:s:ss Ab4:s G4:s F4:s:se',
43:'E4:e:ten r:e C5:e:ten C5:e:ten C5:q:ten C5:e:ten Db5:e:ten',
44:'E5:e:ten F5:e:ten G5:q:ten Ab5:e:ten Bb5:e:ten Ab5:s:ss G5:s F5:e:se',
45:'G6:q:ten F6:q:ten Eb6:e:ss F6:e:se Eb6:s:ss D6:s C6:e:se'},
'ob':{
41:'C5+E5:q:ten G4+C5:q:ten Ab4+Db5:e:ten G4+C5:e:ten F#4+B4:q:ten',
42:'G4+C5:q:ten Eb4+G4:e:ss F4+Ab4:e:se G4+Bb4:e:ten F4+Ab4:e:ten Eb4+G4:s:ss F4+Ab4:s Eb4+G4:s Db4+F4:s:se',
43:'C4+E4:e:ten r:e G4+C5:e:ten G4+C5:e:ten G4+C5:q:ten G4+C5:e:ten Ab4+Db5:e:ten',
44:'C5+E5:e:ten Db5+F5:e:ten Eb5+G5:q:ten F5+Ab5:e:ten G5+Bb5:e:ten F5+Ab5:s:ss Eb5+G5:s Db5+F5:e:se',
45:'G5+C6:q:ten F5+Bb5:q:ten Eb5+Ab5:e:ss F5+Bb5:e:se Eb5+Ab5:s:ss D5+G5:s C5+F5:e:se'},
'cl':{
41:'D5+F#5:q:ten A4+D5:q:ten Bb4+Eb5:e:ten A4+D5:e:ten G#4+C#5:q:ten',
42:'A4+D5:q:ten F4+A4:e:ss G4+Bb4:e:se A4+C5:e:ten G4+Bb4:e:ten F4+A4:s:ss G4+Bb4:s F4+A4:s Eb4+G4:s:se',
43:'D4+F#4:e:ten r:e A4+D5:e:ten A4+D5:e:ten A4+D5:q:ten A4+D5:e:ten Bb4+Eb5:e:ten',
44:'D5+F#5:e:ten Eb5+G5:e:ten F5+A5:q:ten G5+Bb5:e:ten A5+C6:e:ten G5+Bb5:s:ss F5+A5:s Eb5+G5:e:se',
45:'A5+D6:q:ten G5+C6:q:ten F5+Bb5:e:ss G5+C6:e:se F5+Bb5:s:ss E5+A5:s D5+G5:e:se'}}
for p,bars in phr.items():
    for m,s in bars.items():put(p,m,s)
for p in ('pic','xy'):put(p,45,'C6:q:ten Bb5:q:ten Ab5:e:ss Bb5:e:se Ab5:s:ss G5:s F5:e:se');dynamics(p,45,'f')
for p in ('hn12','hn34'):
    put(p,45,'D5+G5:q:ten C5+F5:q:ten Bb4+Eb5:e:ss C5+F5:e:se Bb4+Eb5:s:ss A4+D5:s G4+C5:e:se');dynamics(p,45,'f')
# Triplets retain their notated type and carry exact rational duration.
def tri(s):
    out=seq(s)
    for e in out:e['dur']*=Fraction(2,3);e['tuplet']=(3,2)
    out[0]['tuplet_start']=True;out[-1]['tuplet_stop']=True
    return out

def join(*groups):return [e for g in groups for e in g]
def lyrics(p,m,syllables):
    es=[e for e in data[p][m][1] if e.get('pitch') not in (None,'r')]
    assert len(es)==len(syllables),(p,m,len(es),syllables)
    for e,t in zip(es,syllables):
        if t:e['lyric']=t
# C opening cadence at m.46, new quarter-note tempo 137.
TEMPOS={1:160,46:137}
REHEARSALS={1:'Intro.',15:'A',23:'A′',31:'B',39:'B′',46:'C'}
for p,n in [('pic','E5'),('fl','C6'),('ob','C5+E5'),('cl','D5+F#5'),('hn12','G4+B4'),('hn34','G4+B4'),('xy','E5')]:put(p,46,n+':q:ten r:q r:h')
put('ti',46,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',46,'f')
for m in (46,47):put('bd',m,'u:q u:q u:q u:q')
dynamics('bd',46,'f');wedge('bd',47,'diminuendo');wedge('bd',47,'stop',16);dynamics('bd',47,'mp',16)
put('tam',46,'u:w:ls');dynamics('tam',46,'f')
put('ti',48,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',48,'mf')
put('cy',48,'u:w:ls');dynamics('cy',48,'mf');words('cy',48,'C.Cyms.')
for m in range(46,51):
    for p,n in [('v1','G3+G4'),('v2','C4')]:put(p,m,join(*[tri(f'{n}:e:st {n}:e:st {n}:e:st') for _ in range(3)],tri(f'r:e {n}:e:st {n}:e:st')))
    for p,octv in [('va',3),('vc',2)]:
        middles=['Db']*4 if m in (46,48,50) else ['Eb','Eb','Eb','Db']
        put(p,m,join(*[tri(f'C{octv}:e:ss {mid}{octv}:e C{octv}:e:se') for mid in middles]))
    put('cb',m,'C3:q:ten C3:q:ten C3:q:ten C3:q:ten')
for p in ('v1','v2','va','vc','cb'):dynamics(p,46,'f');dynamics(p,48,'mf')
words('v1',46,'non div.')
# Guitar: unpitched cross heads and rhythmic slashes, not guessed chord voicings.
def muted(g):
    for e in g:
        if e.get('pitch')=='u':e['display']='G5';e['notehead']='x'
    return g
for m in (46,47,50):
    first=tri('slash:q u:e') if m in (46,50) else tri('u:e r:e u:e')
    put('gt',m,muted(join(first,tri('u:e u:e u:e'),tri('u:e u:e u:e'),tri('u:e r:e u:e'))))
direction('gt',46,'harmony','C5');words('gt',46,'Heavyに、太く、タイトに')
# Voice and clarinet duet.
put('vo',48,join(seq('G4:q:ts'),tri('G4:q:te F4:e'),seq('F4:q'),tri('r:e r:e F4:e')))
put('vo',49,join(tri('Ab4:q Ab4:e'),tri('Bb4:q Ab4:e'),seq('G4:q'),tri('r:e r:e F4:e')))
put('vo',50,join(seq('G4:q:ts'),tri('G4:q:te F4:e'),seq('F4:q'),tri('r:e r:e F4:e')))
lyrics('vo',48,['あ','ー','な','た','わ']);lyrics('vo',49,['か','り','ま','す','か？','ル']);lyrics('vo',50,['ー','ー','ル','が','わ'])
put('cl',48,join(seq('A4+A5:q:ts:ss'),tri('A4+A5:q:te G4+G5:e'),seq('G4+G5:q:se'),tri('r:e r:e G4+G5:e:ss')))
put('cl',49,join(tri('Bb4+Bb5:q Bb4+Bb5:e'),tri('C5+C6:q Bb4+Bb5:e'),seq('A4+A5:q:se'),tri('r:e r:e A4+A5:e:ss')))
put('cl',50,join(seq('A4+A5:q:ts'),tri('A4+A5:q:te G4+G5:e'),seq('G4+G5:q:se'),tri('r:e r:e G4+G5:e:ss')))
dynamics('cl',48,'mf')
for p,n in [('tr1','D5'),('tr23','D4')]:
    put(p,49,join(seq('r:h'),tri(f'{n}:e:st {n}:e:st {n}:e:st'),tri(f'{n}:e:st {n}:e:st {n}:e:st')))
    dynamics(p,49,'mf',8);put(p,50,f'{n}:q r:q r:h')
words('tr23',49,'2.',8)
CHECKPOINT=50
# ---- 结束：extend_50.py ----

# ---- 原录入段：extend_55.py ----
# PDF page 12, first system, mm.51–55.
EXTRA_VOICES={}
def putv(p,m,voice,s,st=1):EXTRA_VOICES[p,m,st,voice]=seq(s) if isinstance(s,str) else copy.deepcopy(s)
for m in range(51,56):
    for p in ('v1','v2','cb'):put(p,m,[e for e in data[p][50][1] if 'pitch' in e])
    mids=['Eb','Eb','E','G'] if m in (51,55) else (['Eb','Eb','Eb','Db'] if m==53 else ['Db']*4)
    for p,o in [('va',3),('vc',2)]:put(p,m,join(*[tri(f'C{o}:e:ss {n}{o}:e C{o}:e:se') for n in mids]))
for m in (52,54):put('gt',m,[e for e in data['gt'][50][1] if 'pitch' in e])
put('gt',53,[e for e in data['gt'][47][1] if 'pitch' in e])
for m in (51,55):put('gt',m,muted(join(tri('u:e r:e u:e'),tri('u:e u:e u:e'),seq('r:h'))))
# Vocal line, including the written syllable splits in the English phrase.
put('vo',51,join(tri('Db4:q Db4:e'),tri('F4:q E4:e'),seq('C4:q r:q')))
put('vo',52,join(seq('G4:q:ts'),tri('G4:q:te F4:e'),seq('F4:q'),tri('r:e r:e F4:e')))
put('vo',53,join(tri('Ab4:q Ab4:e'),tri('Bb4:q Ab4:e'),seq('G4:q'),tri('r:e r:e F#4:e')))
put('vo',54,join(seq('G4:q C5:q B4:q'),tri('G4:e r:e G4:e')))
put('vo',55,join(seq('Ab4:q'),tri('G4:q F4:e'),seq('E4:q r:q')))
for m,ls in {51:['か','り','ま','す','か'],52:['Wi','-','l','d','S'],53:['c','ree','n','ba','roque','う'],54:['た','って','おど','って','う'],55:['ばい','あい','ま','しょう']}.items():lyrics('vo',m,ls)
put('cl',51,join(tri('Eb4+Eb5:q Eb4+Eb5:e'),tri('G4+G5:q F#4+F#5:e'),seq('D4+D5:q:se r:q')))
put('cl',52,join(seq('A4+A5:q:ts:ss'),tri('A4+A5:q:te G4+G5:e'),seq('G4+G5:q:se'),tri('r:e r:e G4+G5:e')))
put('cl',53,join(tri('Bb4+Bb5:q Bb4+Bb5:e'),tri('C5+C6:q Bb4+Bb5:e'),seq('A4+A5:q'),tri('r:e r:e G#4+G#5:e:ss')))
put('cl',54,join(seq('A4+A5:q:se D5+D6:q C#5+C#6:q'),tri('A4+A5:e r:e A4+A5:e:ss')))
put('cl',55,join(seq('Bb4+Bb5:q:se'),tri('A4+A5:q G4+G5:e'),seq('F#4+F#5:q r:q')))
dynamics('cl',52,'mf')
put('ob',52,join(seq('G5:q:ts:ss'),tri('G5:q:te:se F5:e'),seq('F5:q'),tri('r:e r:e F5:e')))
put('ob',53,join(tri('Ab5:q Ab5:e'),tri('Bb5:q Ab5:e'),seq('G5:q'),tri('r:e r:e F#5:e:ss')))
put('ob',54,join(seq('G5:q:se C6:q B5:q'),tri('G5:e r:e G5:e:ss')))
put('ob',55,join(seq('Ab5:q:se'),tri('G5:q F5:e'),seq('E5:q r:q')))
words('ob',52,'1.');dynamics('ob',52,'mf')
put('pic',53,join(seq('r:h r:q'),tri('r:e r:e F#4:e:ss')))
put('pic',54,join(seq('G4:q:se C5:q B4:q'),tri('G4:e r:e G4:e:ss')))
put('pic',55,join(seq('Ab4:q:se'),tri('G4:q:ss F4:e:se'),seq('E4:q r:q')))
put('fl',53,join(seq('r:h r:q'),tri('r:e r:e F#5:e:ss')))
put('fl',54,join(seq('C5:q:se G5:q F#5:q'),tri('D5:e r:e D5:e:ss')))
put('fl',55,join(seq('Eb5:q:se'),tri('D5:q:ss Db5:e:se'),seq('C5:q r:q')))
for p in ('pic','fl'):dynamics(p,53,'mf',Fraction(44,3))
for p in ('hn12','hn34'):
    put(p,54,join(seq('G4+D5:q D5+G5:q C#5+F#5:q'),tri('A4+D5:e r:e A4+D5:e:ss')))
    put(p,55,join(seq('Bb4+Eb5:q:se'),tri('A4+D5:q:ss Ab4+C5:e:se'),seq('G4+B4:q r:q')))
    dynamics(p,54,'mf')
for m in (51,53):
    for p,n in [('tr1','D5'),('tr23','D4')]:put(p,m,join(seq('r:h'),tri(f'{n}:e:st {n}:e:st {n}:e:st'),tri(f'{n}:e:st {n}:e:st {n}:e:st')))
for p,n in [('tr1','D5'),('tr23','D4')]:dynamics(p,51,'mf',8);put(p,52,f'{n}:q r:q r:h')
put('tr1',54,'D5:q r:q r:h');put('tr23',54,'D4:q r:q r:h')
# The shared Trumpet 2,3 staff has genuinely independent voices here.
putv('tr23',54,2,join(seq('A4:q D5:q C#5:q'),tri('A4:e r:e A4:e:ss')))
putv('tr23',55,2,join(seq('Bb4:q:se'),tri('A4:q G4:e'),seq('F#4:q r:q')))
dynamics('tr23',54,'mf')
put('cy',55,'r:h u:h:tr:ls');words('cy',55,'S.Cym.',8);dynamics('cy',55,'p',8);wedge('cy',55,'crescendo',8)
CHECKPOINT=55
# ---- 结束：extend_55.py ----

# ---- 原录入段：extend_59.py ----
# PDF p.12, second system, mm.56–59. Manually read chromatic quintuplets.
TEMPOS[56]=143
REHEARSALS[56]='C′'
def quint(s):
    es=seq(s)
    for e in es:e['dur']*=Fraction(4,5);e['tuplet']=(5,4)
    es[0]['tuplet_start']=True;es[-1]['tuplet_stop']=True
    return es
for p in ('hn12','hn34'):
    put(p,56,'r:h C4+Ab4:q.:ss E4+Bb4:e')
    put(p,57,'Ab4+C5:h:se r:q C4+Ab4:e:ss E4+Bb4:e')
    put(p,58,'Ab4+C5:e Bb4+D5:e C5+Eb5:h:se Bb4+D5:q:ss')
    put(p,59,'Ab4+C5:e E4+Bb4:e C4+Ab4:h:se r:q')
put('cy',56,'u:q:ls r:q r:h');dynamics('cy',56,'mf');wedge('cy',56,'stop')
for m in range(56,60):put('gt',m,'slash:e slash:e r:e slash:e r:e slash:e r:e slash:e')
direction('gt',56,'harmony','Db');direction('gt',58,'harmony','Db7')
put('vo',56,'F4:q. G4:e Ab4:h')
put('vo',57,'r:q F4:e G4:e Ab4:q Bb4:q')
put('vo',58,'B4:q. Bb4:e Bb4:q. Ab4:e')
put('vo',59,'Ab4:q r:q G4:e Ab4:e G4:e F4:e')
for m,ls in {56:['い','の','ち'],57:['お','わ','れ','ば'],58:['は','な','と','ち'],59:['れ','そ','れ','か','ら']}.items():lyrics('vo',m,ls)
runs={
'pic':'D5 E5 F5 G5 Ab5 Bb5 Cb6 Db6 D6 E6 F6 E6 D6 Db6 Cb6 Bb5 Ab5 G5 F5 E5',
'fl':'F5 G5 Ab5 Bb5 Cb6 Db6 D6 E6 F6 G6 Ab6 G6 F6 E6 D6 Db6 Cb6 Bb5 Ab5 G5',
'ob':'F4 G4 Ab4 Bb4 Cb5 Db5 D5 E5 F5 G5 Ab5 G5 F5 E5 D5 Db5 Cb5 Bb4 Ab4 G4',
'cl':'E4+G4 F#4+A4 G4+Bb4 A4+C5 Bb4+Db5 C5+Eb5 Db5+Fb5 Eb5+Gb5 E5+G5 F#5+A5 G5+Bb5 F#5+A5 E5+G5 Eb5+Gb5 Db5+Fb5 C5+Eb5 Bb4+Db5 A4+C5 G4+Bb4 F#4+A4'}
for p,s in runs.items():
    ns=s.split();es=join(*[quint(' '.join(n+':s' for n in ns[i:i+5])) for i in range(0,20,5)])
    es[0]['slur_start']=True;put(p,58,es);dynamics(p,58,'f')
    put(p,59,ns[0]+':s:se r:s r:e r:q r:h')
for p,low,high,near,peak in [('v1','C5','Ab5','G5','Bb5'),('v2','Ab4','F5','E5','G5'),('va','C4','Ab4','G4','Bb4')]:
    put(p,56,f'{low}:e:st {high}:s:ss {near}:s {high}:e:se:st {low}:e:st {high}:s:ss {near}:s {high}:e:se:st {low}:e:st {high}:s:ss {near}:s')
    put(p,57,f'{high}:e:se:st {low}:e:st {high}:s:ss {near}:s {high}:e:se:st {low}:e:st {high}:s:ss {near}:s {high}:s {near}:s {high}:s {peak}:s:se')
    low58={'v1':'B4','v2':'Ab4','va':'B3'}[p]
    put(p,58,f'{low58}:e:st {high}:s:ss {near}:s {high}:e:se:st {low58}:e:st {high}:s:ss {near}:s {high}:e:se:st {low58}:e:st {high}:s:ss {near}:s')
    run={'v1':'E5:s:ss F5:s G5:s Ab5:s:se Bb5:s:ss Ab5:s G5:s F5:s:se','v2':'C5:s:ss Db5:s E5:s F5:s:se G5:s:ss F5:s E5:s Db5:s:se','va':'E4:s:ss F4:s G4:s Ab4:s:se Bb4:s:ss Ab4:s G4:s F4:s:se'}[p]
    put(p,59,f'{high}:e:se:st {low58}:e:st {high}:s:ss {near}:s {high}:e:se:st '+run)
    dynamics(p,56,'mf')
for p in ('vc','cb'):
    for m in range(56,60):put(p,m,' '.join(['Db3:e:st']*8))
    dynamics(p,56,'mf')
CHECKPOINT=59
# ---- 结束：extend_59.py ----

# ---- 原录入段：extend_64.py ----
# PDF p.13 (printed12), mm.60–64.
REHEARSALS[60]='D'
put('ob',60,'r:q C5+E5:e:ss D5+F5:e E5+G5:h:se')
put('ob',61,'C5+E5:e:ss D5+F5:e E5+G5:h:se C5+E5:e:ss D5+F5:e')
put('ob',62,'E5+G5:q:se E5+G5:e:ss F5+Ab5:e G5+Bb5:q:se F5+Ab5:e:ss E5+G5:s Db5+F5:s:se')
put('cl',60,'r:q D5+F#5:e:ss E5+G5:e F#5+A5:h:se')
put('cl',61,'D5+F5:e:ss E5+G5:e F5+A5:h:se D5+F#5:e:ss E5+G5:e')
put('cl',62,'F#5+A5:q:se F#5+A5:e:ss G5+Bb5:e A5+C6:q:se G5+Bb5:e:ss F#5+A5:s Eb5+G5:s:se')
for p in ('ob','cl'):dynamics(p,60,'mf',4)
for p in ('hn12','hn34'):
    put(p,60,'G4+B4:e:ss A4+C5:e B4+D5:h:se G4+B4:e:ss A4+C5:e')
    put(p,61,'B4+D5:h:se G4+B4:e:ss A4+C5:e:se B4+D5:q:ts')
    put(p,62,'B4+D5:q:te B4+D5:e:ss C5+Eb5:e D5+F5:q:se C5+Eb5:e:ss B4+D5:s Ab4+C5:s')
    put(p,63,'A4+C5:h:se r:h');dynamics(p,60,'mf')
for p in ('bs','tb','bt','tu'):
    pitch=lambda n: n+'2+'+n+'3' if p=='bs' else n+('3' if p=='tb' else '2')
    put(p,60,f'{pitch("C")}:h. {pitch("Db")}:q:ts')
    put(p,61,f'{pitch("Db")}:h:te {pitch("D")}:h:ts')
    put(p,62,f'{pitch("D")}:q:te {pitch("Db")}:h.:acc')
    dynamics(p,60,'mf');dynamics(p,62,'sfp',4);wedge(p,62,'crescendo',4);wedge(p,62,'stop',16);dynamics(p,62,'f',16)
words('tb',60,'a2')
for m in (60,63):put('ti',m,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',m,'mf' if m==60 else 'f')
put('ti',64,'C3:q r:q r:h')
put('bd',60,'r:h r:q u:q');dynamics('bd',60,'mf',12)
put('bd',61,'r:h u:q:ls r:q')
put('bd',62,'r:q u:h.:tr:ls');dynamics('bd',62,'mp',4);wedge('bd',62,'crescendo',4)
put('bd',63,'u:q r:q r:h');wedge('bd',63,'stop');dynamics('bd',63,'f')
put('cy',63,'u:q:ls r:q r:h');words('cy',63,'C.Cyms.');dynamics('cy',63,'mf')
put('gt',60,'slash:e slash:e r:e slash:e r:e slash:e slash:e slash:e')
put('gt',61,'r:e slash:e r:e slash:e slash:e slash:e r:e slash:e')
put('gt',62,'r:e slash:e slash:e slash:e r:e slash:e r:e slash:e')
direction('gt',60,'harmony','C');direction('gt',60,'harmony','Dbmaj7',12)
direction('gt',61,'harmony','Dm7',8);direction('gt',62,'harmony','Dbmaj7',4)
for m in (63,64):put('gt',m,'slash:e. slash:s r:q r:h')
direction('gt',63,'harmony','C5')
put('vo',60,'E4:e F4:e G4:h E4:e F4:e')
put('vo',61,'G4:h E4:e F4:e G4:q:ts')
put('vo',62,'G4:q:te G4:e Ab4:e Bb4:q Ab4:e G4:s F4:s')
put('vo',63,'E4:h r:h')
for m,ls in {60:['つ','ぎ','は？','つ','ぎ'],61:['は？','つ','ぎ','は？'],62:['ー','あ','な','た','は','ど','こ'],63:['へ？']}.items():lyrics('vo',m,ls)
for p,low,high,nextn,last,ending in [('v1','C5','C6','Db6','Eb6','Bb5:q Ab5:e:ss G5:s F5:s:se'),('v2','G4','G5','Ab5','Bb5','G5:q F5:e:ss E5:s Eb5:s:se'),('va','C4','C5','Db5','Eb5','Bb4:q Ab4:e:ss G4:s F4:s:se')]:
    put(p,60,f'{low}:q:acc {high}:e. {nextn}:s {high}:q {low}:q:acc')
    put(p,61,f'{high}:e. {nextn}:s {high}:q {low}:q:acc {high}:e. {last}:s')
    put(p,62,f'{high}:q {low}:q:acc '+ending)
    words(p,60,'marc.')
for p in ('vc','cb'):
    put(p,60,' '.join(['C3:e:st']*6+['Db3:e:st']*2))
    put(p,61,' '.join(['Db3:e:st']*4+['D3:e:st']*4))
    put(p,62,' '.join(['D3:e:st']*2+['Db3:e:st']*(4 if p=='vc' else 6)+(['Db2:e:st']*2 if p=='vc' else [])))
# Source repeats the opening accompaniment at the same written octaves.
for m in (63,64):
    for p in ('fl','ob','cl','bs','bt','tu','v1','v2','va','vc','cb'):
        put(p,m,[e for e in data[p][5][1] if 'pitch' in e])
        if m==63:dynamics(p,m,'f')
words('bs',63,'a2');words('va',63,'div.')
CHECKPOINT=64
# ---- 结束：extend_64.py ----

# ---- 原录入段：extend_74.py ----
# PDF pp.14–15 (printed13–14).
for m,source in [(65,7),(66,8),(67,9),(68,10),(69,11),(70,12)]:
    for p in ('pic','fl','ob','cl','bs','bt','tu','xy','v1','v2','va','vc','cb'):
        put(p,m,[e for e in data[p][source][1] if 'pitch' in e])
    put('ti',m,'C3:q r:q r:h')
    put('gt',m,'slash:e. slash:s r:q r:h')
for p in ('hn12','hn34'):
    put(p,67,'G4+D5:w:stop');words(p,67,'gestopft');dynamics(p,67,'f');wedge(p,67,'diminuendo');wedge(p,67,'stop',16);dynamics(p,67,'p',16)
for m in (66,70):
    put('bd',m,'u:w:tr'+(':ls' if m==70 else ''));dynamics('bd',m,'p');wedge('bd',m,'crescendo');wedge('bd',m,'stop',16)
    put('gt',m,'slash:e. slash:s r:q r:e slash:e slash:q');direction('gt',m,'harmony','Db5',12)
dynamics('bd',66,'f',16)
direction('gt',67,'harmony','C5');direction('gt',70,'harmony','C5')
put('ti',67,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',67,'f')
put('cy',67,'u:q:ls r:q r:h');dynamics('cy',67,'mf')
put('ti',70,'C3:w:tr');dynamics('ti',70,'sfp');wedge('ti',70,'crescendo');wedge('ti',70,'stop',16)
words('va',66,'unis.',8);words('va',67,'div.');words('va',70,'unis.',8)
for p in ('tr1','tr23'):
    s='r:e D5:e:st D5:s:ss Eb5:s D5:e:se:st r:e D5:e:st D5:s:ss Eb5:s D5:e:se:st' if p=='tr1' else cl
    for m in (67,68,69):put(p,m,s)
    put(p,70,seq(' '.join(s.split()[:5]))+seq('r:h'))
    dynamics(p,67,'f')
for m in range(67,71):put('tb',m,'C3:e.:acc C4:s r:e C4:e:st r:h')
dynamics('tb',67,'f');dynamics('xy',67,'f');dynamics('pic',69,'f')
KEY_CHANGES={1:-3,71:-4}
TEMPOS[74]=140
def motif(a,b):return f'r:e {a}:e:st {a}:s:ss {b}:s {a}:e:se:st r:e {a}:e:st {a}:s:ss {b}:s {a}:e:se:st'
for p,a,b in [('pic','F5','Gb5'),('fl','F6','Gb6'),('ob','C5+F5','Db5+Gb5'),('cl','D5+G5','Eb5+Ab5'),('xy','F5','Gb5'),('v1','F5','Gb5'),('v2','C5','Db5')]:
    for m in (71,72,73):put(p,m,motif(a,b))
    dynamics(p,71,'f')
runs74={
'pic':'F5:s:ss Gb5:s A5:s Bb5:s:se C6:s:ss Bb5:s A5:s Gb5:s:se',
'fl':'F5:s:ss Gb5:s A5:s Bb5:s:se C6:s:ss Bb5:s A5:s Gb5:s:se',
'ob':'C5+F5:s:ss Db5+Gb5:s E5+A5:s F5+Bb5:s:se G5+C6:s:ss F5+Bb5:s E5+A5:s Db5+Gb5:s:se',
'cl':'D5+G5:s:ss Eb5+Ab5:s F#5+B5:s G5+C6:s:se A5+D6:s:ss G5+C6:s F#5+B5:s Eb5+Ab5:s:se',
'xy':'F5:s:ss Gb5:s A5:s Bb5:s:se C6:s:ss Bb5:s A5:s Gb5:s:se',
'v1':'F5:s:ss Gb5:s A5:s Bb5:s:se C6:s:ss Bb5:s A5:s Gb5:s:se',
'v2':'C5:s:ss Db5:s E5:s F5:s:se G5:s:ss F5:s E5:s Db5:s:se'}
for p,s in runs74.items():put(p,74,[e for e in data[p][71][1] if 'pitch' in e][:5]+seq(s))
for p in ('bs','tb','bt','tu','cb'):
    octave={'tb':3,'bt':2,'tu':1,'cb':2}.get(p,2)
    pitch=lambda n:n+'2+'+n+'3' if p=='bs' else n+str(octave)
    put(p,71,f'{pitch("F")}:h. {pitch("Gb")}:q:ts')
    put(p,72,f'{pitch("Gb")}:h:te {pitch("G")}:h:ts')
    put(p,73,f'{pitch("G")}:q:te {pitch("Gb")}:h.')
    dynamics(p,71,'f');words(p,71,'marc.')
    if p!='bs':put(p,74,f'{pitch("F")}:w');wedge(p,74,'crescendo');wedge(p,74,'stop',16)
put('ti',71,'F3:q r:q r:h');dynamics('ti',71,'f')
put('ti',74,'F3:w:tr');dynamics('ti',74,'p');wedge('ti',74,'crescendo');wedge('ti',74,'stop',16)
put('bd',71,'u:q:ls r:q r:q u:q:ls');dynamics('bd',71,'f')
put('bd',72,'r:h u:q:ls r:q');put('bd',73,'r:q u:q:ls r:h')
for p in ('cy','tam'):put(p,71,'u:w:ls');dynamics(p,71,'f')
put('pf',71,'G3+C4+F4:h. Bb3+C4+F4:q:ts')
put('pf',72,'Bb3+C4+F4:h:te Bb3+C4+F4:h:ts')
put('pf',73,'Bb3+C4+F4:q:te Bb3+C4+F4:h.')
put('pf',74,'F3+C4+F4:w')
put('pf',71,'F1+Db2+F2:h. Gb1+Gb2:q:ts',2)
put('pf',72,'Gb1+Gb2:h:te G1+G2:h:ts',2)
put('pf',73,'G1+G2:q:te Gb1+Gb2:h.',2)
put('pf',74,'F1+F2:w',2);dynamics('pf',71,'f')
put('gt',71,'slash:h. slash:q:ts');put('gt',72,'slash:h:te slash:h:ts');put('gt',73,'slash:q:te slash:h.')
for m,h,o in [(71,'F5',0),(71,'Gb5',12),(72,'G5',8),(73,'Gb5',4)]:direction('gt',m,'harmony',h,o)
put('va',71,'r:e F4:e:st r:e F4:e:st F4:s:ss Gb4:s F4:e:se:st r:e F4:e:st')
put('va',72,'r:e F4:e:st F4:s:ss Gb4:s F4:e:se:st r:e F4:e:st r:e F4:e:st')
put('va',73,'F4:s:ss Gb4:s F4:e:se:st r:e F4:e:st r:e F4:e:st F4:s:ss Gb4:s F4:e:se:st')
put('va',74,seq('r:e F4:e:st F4:s:ss Gb4:s F4:e:se:st')+seq('F4:s:ss Gb4:s A4:s Bb4:s:se C5:s:ss Bb4:s A4:s Gb4:s:se'));dynamics('va',71,'f')
put('vc',71,'F2:q:acc F3:e:ss Gb3:e:se:st F3:q Gb2:q:acc')
put('vc',72,'F3:e:ss Gb3:e:se:st F3:q G2:q:acc F3:e:ss G3:e:se:st')
put('vc',73,'F3:q Gb2:q:acc F3:e:ss Gb3:e:se:st F3:q')
put('vc',74,'F2:q:acc F3:e:st F3:e:st F3:s:ss Gb3:s A3:s Bb3:s:se C4:s:ss Bb3:s A3:s Gb3:s:se');dynamics('vc',71,'f')
CHECKPOINT=74
# ---- 结束：extend_74.py ----

# ---- 原录入段：extend_80.py ----
# PDF pp.16–17 (printed15–16), mm.75–80.
KEY_CHANGES[75]=-3;TEMPOS[75]=96;REHEARSALS[75]='E'
def sext(s):
    es=seq(s)
    for e in es:e['dur']*=Fraction(2,3);e['tuplet']=(6,4)
    es[0]['tuplet_start']=True;es[-1]['tuplet_stop']=True
    return es
def sext_ostinato(n,accent=True):
    return join(*[sext(' '.join([n+':s'+(':acc' if accent else ''),'r:s']+[n+':s']*4)) for _ in range(3)],sext(' '.join([n+':s'+(':acc' if accent else '')]+[n+':s']*5)))
for m,hn,tr,tbhigh in [(75,'D','A4','G3'),(76,'Eb','Bb4','Ab3'),(77,'E','B4','A3')]:
    for p in ('hn12','hn34'):put(p,m,f'{hn}4+{hn}5:w:acc')
    put('tr1',m,f'{tr}:w:acc');put('tb',m,f'C3+{tbhigh}:w:acc')
for p in ('hn12','hn34'):put(p,78,'C#4+C#5:h.:acc E4+E5:q:acc')
put('tr1',78,'G#4:h.:acc B4:q:acc');put('tb',78,'F#3+C4:h.:acc F3+A3:q')
for m in range(75,79):
    for p in ('bt','tu'):put(p,m,'C2:w:acc')
    for p,n,accent in [('tr23','D4+D5',True),('ti','C3',False),('tam','u',False),('v1','C6',True),('vc','C3',True),('cb','C3',True)]:put(p,m,sext_ostinato(n,accent))
    for p,n,hi,mid in [('v2','C5','Eb5','D5'),('va','C4','Eb4','D4')]:
        put(p,m,join(*[tri(f'{n}:e:acc:st {n}:s {hi}:s {mid}:s {hi}:s') for _ in range(4)]))
    put('bd',m,'u:q:ls r:q r:h')
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu','ti','bd','tam','v1','v2','va','vc','cb'):dynamics(p,75,'f')
for p in ('v1','v2','va','vc'):words(p,75,'marc.')
words('tam',75,'Snare Drum');put('cy',75,'u:w:ls');dynamics('cy',75,'f')
put('vo',75,'r:q G4:e G4:e G4:e F4:e G4:e Ab4:e')
put('vo',76,'G4:e. C4:s C4:q r:e C4:s D4:s Eb4:s F4:s G4:s C5:s')
put('vo',77,'C5:e B4:s C5:s G4:e C4:e r:e C4:s D4:s Eb4:s C4:s Eb4:s G4:s')
put('vo',78,'F#4:e. G4:s A4:q r:e F4:s G4:s Ab4:s F4:s Ab4:s C5:s')
for m,ls in {75:['き','ら','め','き','が','ど'],76:['う','し','た','た','い','く','つ','だ','そ'],77:['の','て','い','ど','か','く','ち','ほ','ど','に','も'],78:['な','い','な','に','げ','の','い','い','わ']}.items():lyrics('vo',m,ls)
TIME_CHANGES[79]=(6,8);words('pic',79,'(♪ = ♪)')
def lilt(a,b,c,first='r:e'):
    return join(seq(first),tri(f'{a}:s:ss {b}:s {a}:s:se'),seq(f'{c}:e:ten r:e'),tri(f'{a}:s:ss {b}:s {a}:s:se'),seq(f'{c}:e:ten'))
for p,a,b,c in [('fl','G6','F#6','D6'),('ob','G5','F#5','D5'),('cl','A5','G#5','E5'),('xy','G5','F#5','D5')]:
    for m in (79,80):put(p,m,lilt(a,b,c))
    dynamics(p,79,'f')
for p in ('ob','cl'):words(p,79,'a2')
def punct(a,b):return f'{a}:e:acc:st r:e r:e {b}:e:acc:st r:e r:e'
for p,a,b,c,d in [('bs','G2+D3','Ab2+Eb3','A2+G3','Ab2+Eb3'),('tb','G3+B3','Ab3+C4','A3+D4','Ab3+C4'),('bt','D3','Eb3','G3','Eb3'),('tu','G2','Ab2','A2','Ab2')]:
    put(p,79,punct(a,b));put(p,80,punct(c,d))
dynamics('bs',79,'f')
for m in (79,80):
    put('tr1',m,join(seq('r:e'),tri('A5:s A5:s A5:s'),seq('r:e r:e'),tri('A5:s A5:s A5:s'),seq('r:e')))
for m,a,b in [(79,'A4+C#5','Bb4+D5'),(80,'B4+E5','Bb4+D5')]:
    put('tr23',m,join(seq('r:e'),tri(f'{a}:s {a}:s {a}:s'),seq('r:e r:e'),tri(f'{b}:s {b}:s {b}:s'),seq('r:e')))
put('ti',79,'G2:e r:e r:e r:q.')
for p in ('bd','cy'):put(p,79,'u:e:ls r:e r:e r:q.')
for m in (79,80):put('tam',m,join(*[tri(s) for s in ['u:s r:s u:s','u:s u:s u:s','u:s r:s u:s']*2]))
put('vo',79,'B4:e. G4:s G4:e:ts G4:q:te G4:s Ab4:s')
put('vo',80,'G4:q.:ts G4:q:te G4:s Ab4:s')
lyrics('vo',79,['け','に','は','ー','ど','れ']);lyrics('vo',80,['も','ー','こ','れ'])
put('v1',79,lilt('G5','F#5','D5','B5:e:acc:st'));put('v1',80,lilt('G5','F#5','D5'));dynamics('v1',79,'f')
put('v2',79,'D5:e:st r:e D4:e:ten E4:e:st r:e E4:e:ten')
put('v2',80,'G4:e:st r:e G4:e:ten E4:e:st r:e E4:e:ten')
put('va',79,'B3:e:st r:e B3:e:ten C4:e:st r:e C4:e:ten')
put('va',80,'D4:e:st r:e D4:e:ten C4:e:st r:e C4:e:ten')
for p in ('vc','cb'):
    for m,a,b in [(79,'G3','Ab3'),(80,'A3','Ab3')]:
        put(p,m,join(*[join(seq(f'{n}:e:acc:st'),tri(f'{n}:s {n}:s {n}:s'),seq(f'{n}:e:ten')) for n in (a,b)]))
for p in ('v2','va','vc','cb'):dynamics(p,79,'f')
CHECKPOINT=80
# ---- 结束：extend_80.py ----

# ---- 原录入段：extend_84.py ----
# PDF p.18, printed17, mm.81–84.
for m,source in [(81,79),(82,80)]:
    for p in ('fl','bs','tr1','tr23','tb','bt','tu','tam','v2','va','vc','cb'):put(p,m,[e for e in data[p][source][1] if 'pitch' in e])
    for p in ('pic','xy','v1'):put(p,m,lilt('C6','B5','G5'))
    put('ob',m,lilt('G5+C6','F#5+B5','D5+G5'))
    put('cl',m,lilt('A5+D6','G#5+C#6','E5+A5'))
    put('vo',m,'G4:q.:ts G4:q:te G4:s Ab4:s')
lyrics('vo',81,['も','ー','な','ら']);lyrics('vo',82,['ない','ー','な','ら'])
TIME_CHANGES[83]=(3,4);TEMPOS[83]=98;REHEARSALS[83]='E′';words('pic',83,'(♪ = ♪)')
def sept(s):
    es=seq(s)
    for e in es:e['dur']*=Fraction(4,7);e['tuplet']=(7,4)
    es[0]['tuplet_start']=True;es[-1]['tuplet_stop']=True
    return es
for p,ns,top in [('pic','C5 D5 Eb5 F5 G5 Ab5 Bb5','C6'),('fl','C6 D6 Eb6 F6 G6 Ab6 Bb6','C7'),('ob','C5 D5 Eb5 F5 G5 Ab5 Bb5','C6'),('cl','D5 E5 F5 G5 A5 Bb5 C6','D6')]:
    run=sept(' '.join(n+':s' for n in ns.split()));run[0]['slur_start']=True;run[-1]['slur_stop']=True
    put(p,83,seq('r:q r:q')+run);put(p,84,seq(f'{top}:e r:e r:q')+run);dynamics(p,83,'f',8)
for p in ('ob','cl'):words(p,83,'a2',8)
for p in ('hn12','hn34'):
    for m in (83,84):put(p,m,join(seq('G4+D5:e:acc'),tri('G4+D5:s G4+D5:s G4+D5:s'),seq('G4+D5:h:acc')))
    dynamics(p,83,'mf');words(p,83,'risoluto')
for p,a,b in [('bs','C2+C3','Ab2+Eb3'),('tb','G3+C4','Ab3+C4'),('bt','C3','Ab2'),('tu','C2','Ab1'),('vc','C3','Ab2'),('cb','C3','Ab2')]:
    for m,n in [(83,a),(84,b)]:put(p,m,f'{n}:e:st r:e r:q r:e {n}:e:ten')
for p in ('bs','vc','cb'):dynamics(p,83,'f')
for p in ('vc','cb'):
    data[p][83][1][0]['articulations']=['accent'];data[p][83][1][0]['art']='accent';words(p,83,'risoluto')
put('ti',83,'C3:s:gr C3:s:gr C3:q. r:q.');dynamics('ti',83,'f')
for m in (83,84):
    for p in ('bd','cy'):put(p,m,'u:e:ls r:e r:e r:q.')
    put('tam',m,join(seq('u:e'),tri('u:s u:s u:s'),seq('u:e'),tri('u:s u:s u:s'),sext('u:s u:s u:s u:s u:s u:s')))
for p in ('bd','cy','tam'):dynamics(p,83,'f')
put('vo',83,'G4:q.:ts G4:q:te r:e');lyrics('vo',83,['ない','ー'])
put('vo',84,'r:q C4:e D4:e Eb4:e G4:e');lyrics('vo',84,['お','り','て','も'])
for m in (83,84):
    put('v1',m,'C5:e:acc C6:s:st B5:s:st C6:s:st G5:s:st Ab5:s:st F#5:s:st G5:s:st D5:s:st Eb5:s:st B4:s:st')
    put('v2',m,'C4+C5:e:acc C5+C6:s:st B4+B5:s:st C5+C6:s:st G4+G5:s:st Ab4+Ab5:s:st F#4+F#5:s:st G4+G5:s:st D4+D5:s:st Eb4+Eb5:s:st B3+B4:s:st')
    put('va',m,'C4:e:acc C5:s:st B4:s:st C5:s:st G4:s:st Ab4:s:st F#4:s:st G4:s:st D4:s:st Eb4:s:st B3:s:st')
for p in ('v1','v2','va'):dynamics(p,83,'f');words(p,83,'risoluto')
words('v2',83,'div.')
CHECKPOINT=84
# ---- 结束：extend_84.py ----

# ---- 原录入段：extend_88.py ----
# PDF p.19 (printed18), mm.85–88.
for p in ('pic','fl','ob','cl'):
    put(p,85,[e for e in data[p][84][1] if 'pitch' in e])
    top={'pic':'C6','fl':'C7','ob':'C6','cl':'D6'}[p]
    put(p,86,f'{top}:e r:e r:q r:q')
for p in ('hn12','hn34'):
    put(p,85,[e for e in data[p][84][1] if 'pitch' in e])
    put(p,86,'D5:e C5:s:st Bb4:s:st A4:q Bb4:s:ss C5:s D5:s Eb5:s:se');words(p,86,'a2')
    put(p,87,'C5+Eb5:h C4+G4:q');put(p,88,'C4+F4:h C4+G4:q');words(p,87,'espress.')
for p,a,b in [('bs','A2+Eb3','Ab2+Eb3'),('tb','A3+C4','Ab3+C4'),('bt','A2','Ab2'),('tu','A1','Ab1'),('vc','A2','Ab2'),('cb','A2','Ab2')]:
    put(p,85,f'{a}:e:st r:e r:q r:e {a}:e:ten')
    put(p,86,f'{b}:e:st r:e r:q {b}:q:ten')
for p in ('vc','cb'):
    for m in (85,86):
        data[p][m][1][0]['art']='accent';data[p][m][1][0]['articulations']=['accent']
put('ti',86,'r:q. C3:q.:tr');dynamics('ti',86,'mp',6);wedge('ti',86,'crescendo',6)
put('ti',87,'F3:q r:q r:q');wedge('ti',87,'stop');dynamics('ti',87,'f')
for m in (85,86,87):
    for p in ('bd','cy'):put(p,m,'u:e:ls r:e r:e r:q.')
for p in ('bd','cy'):dynamics(p,87,'f')
for m in range(85,89):put('tam',m,[e for e in data['tam'][83][1] if 'pitch' in e])
KEY_CHANGES[87]=-4
put('pf',85,'r:q r:q C5:s D5:s Eb5:s G5:s')
put('pf',85,seq('r:q r:q')+[{'clef':'G2'}]+seq('C4:s D4:s Eb4:s G4:s'),2);dynamics('pf',85,'f',8)
put('pf',86,'F5:e Eb5:s D5:s C5:q D5:s Eb5:s F5:s G5:s')
put('pf',86,'F4:e Eb4:s D4:s C4:q D4:s Eb4:s F4:s G4:s',2)
for m,n in [(87,'Ab'),(88,'Bb')]:
    put('pf',m,f'{n}5:h C6:q');put('pf',m,f'{n}4:h C5:q',2)
    put('va',m,f'{n}4:h C5:q')
put('vo',85,'F4:e Eb4:s D4:s C4:h');lyrics('vo',85,['ぶ','た','い','だ'])
put('vo',87,'r:e F4:e F4:e G4:e Ab4:e C5:e');lyrics('vo',87,['こ','と','ば','だ','け'])
put('vo',88,'Bb4:q r:q Ab4:e G4:e');lyrics('vo',88,['じゃ','た','り'])
for p,o in [('v1',5),('va',4)]:
    put(p,85,[e for e in data[p][84][1] if 'pitch' in e])
    put(p,86,[e for e in data[p][84][1] if 'pitch' in e][:7]+seq(f'G{o}:s:ss B{o-1}:t C{o}:t D{o}:t Eb{o}:t F{o}:t G{o}:t:se'))
put('v2',85,[e for e in data['v2'][84][1] if 'pitch' in e])
put('v2',86,[e for e in data['v2'][84][1] if 'pitch' in e][:7]+seq('G4+G5:s:ss B3+B4:t C4+C5:t D4+D5:t Eb4+Eb5:t F4+F5:t G4+G5:t:se'))
for p,a,b,c in [('v1','Ab5','G5','F5'),('v2','C5','Bb4','Ab4')]:
    put(p,87,f'{a}:s:acc {b}:s {a}:s {c}:s r:s {a}:s:acc {b}:s {a}:s {c}:s r:s {a}:s:acc {b}:s')
    put(p,88,f'{a}:s:acc {c}:s r:s {a}:s:acc {b}:s {a}:s {c}:s r:s {a}:s:acc {b}:s {a}:s {c}:s')
    dynamics(p,87,'f')
words('v2',87,'unis.');dynamics('va',87,'f');words('va',87,'legato')
for p in ('vc','cb'):
    for m,n in [(87,'F3'),(88,'Db3')]:put(p,m,seq(' '.join([f'{n}:e {n}:s:st {n}:s:st']*3)))
    dynamics(p,87,'f')
CHECKPOINT=88
# ---- 结束：extend_88.py ----

# ---- 原录入段：extend_92.py ----
# PDF p.20 (printed19), mm.89–92.
for p in ('hn12','hn34'):
    put(p,89,'G4+C5:h F4+Bb4:e:ss G4+C5:e:se')
    put(p,90,'G4:e. F4:s F4:h');words(p,90,'a2')
    put(p,91,'r:h Eb5:q:ts');putv(p,91,2,'Bb4:h.:ts')
    put(p,92,'Eb5:h.:te');putv(p,92,2,'Bb4:h.:te')
    wedge(p,91,'crescendo');wedge(p,92,'stop',12)
put('tr1',92,'Bb5:h.');put('tr23',92,'Eb5+F5:h.')
for p in ('tr1','tr23'):dynamics(p,92,'mf');wedge(p,92,'crescendo');wedge(p,92,'stop',12)
for p,n in [('tb','Eb3+Bb3'),('bt','Eb3'),('tu','Eb2')]:
    put(p,91,f'{n}:h.:ts');put(p,92,f'{n}:h.:te');dynamics(p,91,'mp');wedge(p,91,'crescendo');wedge(p,92,'stop',12)
put('ti',92,'r:q F3:h:tr');dynamics('ti',92,'p',4);wedge('ti',92,'crescendo',4);wedge('ti',92,'stop',12)
for m in range(89,93):put('tam',m,[e for e in data['tam'][83][1] if 'pitch' in e])
put('pf',89,'F5:h Eb5:e F5:e');put('pf',89,'F4:h Eb4:e F4:e',2)
for m in (90,91,92):
    put('pf',m,'C5:e C6:s B5:s C6:s G5:s Ab5:s E5:s F5:s C5:s D5:s B4:s')
    put('pf',m,'C4:e C5:s B4:s C5:s G4:s Ab4:s E4:s F4:s C4:s D4:s B3:s',2)
put('vo',89,'G4:e. F4:s F4:q Eb4:e F4:e');lyrics('vo',89,['な','い','の','わ','か'])
put('vo',90,'C4:e. Bb3:s Bb3:h');lyrics('vo',90,['っ','て','る？'])
put('vo',92,'r:q F4:e G4:e Ab4:s G4:s F4:s F4:s');lyrics('vo',92,['ね','え','ほん','き','だ','そう'])
put('v1',89,'r:s C6:s:acc B5:s C6:s G5:s r:s C6:s:acc B5:s C6:s G5:s r:s C6:s:acc')
put('v2',89,'r:s Ab5:s:acc G5:s Ab5:s C5:s r:s Ab5:s:acc G5:s Ab5:s C5:s r:s Ab5:s:acc')
for p,a,b,n in [('v1','Ab5','G5','F5'),('v2','F5','E5','C5')]:
    t=tri(f'{a}:s {b}:s {a}:s')
    put(p,90,join(seq('r:e'),t,seq(f'{n}:e:st'),t,seq(f'{n}:e:st'),t))
    put(p,91,join(seq(f'{n}:e:st'),t,seq(f'{n}:e:st'),t,seq(f'{n}:e:st'),t))
    dynamics(p,90,'mf',2);words(p,90,'poco a poco cresc.',6)
t=tri('Db6:s C6:s Db6:s')
put('v1',92,join(seq('F5:e:st'),t,seq('Ab5:e:st'),t,seq('Ab5:e:st'),t))
put('v2',92,[e for e in data['v2'][91][1] if 'pitch' in e])
put('va',89,'F4:h Eb4:e:ss F4:e:se')
put('va',90,'C4:e. Bb3:s Bb3:h');wedge('va',90,'crescendo',4);wedge('va',91,'stop')
put('va',91,'Eb4:h Ab4:q:ts');dynamics('va',91,'mf')
put('va',92,'Ab4:q:te Db5:h')
for p in ('vc','cb'):
    put(p,89,' '.join(['D3:e D3:s:st D3:s:st']*3))
    for m in (90,91):put(p,m,join(seq('Db3:e'),tri('Db3:s Db3:s Db3:s'),seq('Db3:e'),tri('Db3:s Db3:s Db3:s'),tri('Db3:s Db3:s Db3:s'),seq('Db3:e')))
    put(p,92,join(seq('Db3:e'),tri('Db3:s Db3:s Db3:s'),seq('Db3:e'),tri('Db3:s Db3:s Db3:s'),seq('Db3:q:acc')))
    dynamics(p,90,'mf');words(p,90,'poco a poco cresc.',6)
for p in ('v1','v2','va','vc','cb'):wedge(p,92,'crescendo');wedge(p,92,'stop',12)
CHECKPOINT=92
# ---- 结束：extend_92.py ----

# ---- 原录入段：extend_96.py ----
# PDF p.21 (printed20), mm.93–96. Piano triplets cross the two treble staves.
TIME_CHANGES[93]=(4,4);KEY_CHANGES[93]=-3;REHEARSALS[93]='F'
for p in ('hn12','hn34'):
    put(p,93,'G4+D5:w:ts');put(p,94,'G4+D5:w:te')
    dynamics(p,93,'f');wedge(p,93,'diminuendo');wedge(p,94,'stop');dynamics(p,94,'mp');wedge(p,94,'diminuendo');wedge(p,94,'stop',16);dynamics(p,94,'p',16)
put('tr1',93,'A5:w');put('tr23',93,'A4+D5:w')
for p in ('tr1','tr23'):dynamics(p,93,'f');wedge(p,93,'diminuendo');wedge(p,93,'stop',16);dynamics(p,93,'p',16)
for m,s in {93:'G3+C4:h Ab3+C4:h',94:'G3+C4:h Ab3+C4:h',95:'G3+C4:h Bb3+C4:h',96:'A3+C4:h Ab3+Db4:h'}.items():put('tb',m,s)
for m,s in {93:'E3:h Eb3:h',94:'D3:h F3:h',95:'E3:h Eb3:h',96:'Eb3:w'}.items():put('bt',m,s)
for m,s in {93:'C2:h Ab1:h',94:'G1:h Db2:h',95:'C2:h Gb2:h',96:'F2:h Db2:h'}.items():put('tu',m,s)
for p in ('tb','bt','tu'):
    dynamics(p,93,'f');wedge(p,93,'diminuendo');wedge(p,94,'stop');dynamics(p,94,'mp');wedge(p,96,'crescendo');wedge(p,96,'stop',16);dynamics(p,96,'mf',16)
put('ti',93,'C3:q:acc r:q r:h');dynamics('ti',93,'f')
for p in ('bd','cy'):put(p,93,'u:e:ls r:e r:e r:q. r:q');dynamics(p,93,'f')
put('tam',93,'u:e r:e r:q r:h')
put('bd',96,'r:h u:h:tr:ls');dynamics('bd',96,'p',8);wedge('bd',96,'crescendo',8)
trip=tri('C5+G5+C6:s C5+G5:s C5+G5:s');trip[1]['staff']=2
beat=seq('C5+G5+C6:e')+trip
for m in range(93,97):
    put('pf',m,join(*[copy.deepcopy(beat) for _ in range(4 if m<96 else 3)])+(seq('C5+G5+C6:e r:e') if m==96 else []))
    put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
data['pf'][96][2].append({'clef':'F4'})
put('vo',93,'E4:s F4:s E4:e:ts E4:q:te r:h');lyrics('vo',93,['よ','ー','ー','ー'])
for m in (93,94,95):put('v1',m,'C6:w'+(':ts' if m==93 else ':te:ts'))
put('v1',96,'C6:h:te Bb5:h')
put('v2',93,'G5:w:ts');put('v2',94,'G5:w:te:ts');put('v2',95,'G5:w:te');put('v2',96,'Eb5:h Db5:h')
for m,s in {93:'C5:h Eb4:h',94:'D4:h F4:h',95:'G4:h Bb4:h',96:'A4:h Ab4:h'}.items():put('va',m,s)
for m,s in {93:'C3:h Ab2:h',94:'G2:h Eb2:h',95:'C2:h Gb2:h',96:'F2:h Db3:h'}.items():put('vc',m,s)
for m,s in {93:'C3:h Ab2:h',94:'G2:h Eb3:h',95:'C3:h Gb2:h',96:'F2:h Db3:h'}.items():put('cb',m,s)
for p in ('v1','v2','va','vc','cb'):
    dynamics(p,93,'f');wedge(p,93,'diminuendo');wedge(p,94,'stop');dynamics(p,94,'mp');wedge(p,96,'crescendo');wedge(p,96,'stop',16);dynamics(p,96,'f',16)
CHECKPOINT=96
# ---- 结束：extend_96.py ----

# ---- 原录入段：extend_111.py ----
# PDF p.22 (printed21): mm.97–111, visually transcribed.
TEMPOS.update({101:145,102:120,105:117});REHEARSALS[102]='G'
words('pic',97,'rit.')
put('bd',97,'u:q:ls r:q r:h');dynamics('bd',97,'mf');wedge('bd',97,'stop')
put('cy',97,'u:w:ls');words('cy',97,'Tam-tam');dynamics('cy',97,'mf')
for m,s in {
97:'r:q C5+G5:e:ss C5+G5:e C5+G5:e Bb4+F5:e C5+G5:e Db5+Ab5:e:se',
98:'C5+G5:q:ss C5+G5:e C5+G5:e C5+G5:e Bb4+F5:e C5+G5:e Db5+Ab5:e:se',
99:'C5+G5:q:ss C5+C6:q B4+B5:q G4+G5:q:se',
100:'Ab4+Ab5:e:ss E4+E5:e F4+F5:e Db4+Db5:e C4+C5:q B3+B4:q',
101:'C4+C5:w:se'}.items():put('pf',m,s)
dynamics('pf',97,'mp')
for m in range(97,101):put('pf',m,'C1+C2:w'+(':ts' if m==97 else ':te' if m==100 else ':te:ts'),2)
put('ti',102,'C3:t:gr C3:t:gr C3:q r:q r:h');dynamics('ti',102,'f')
words('tam',102,'Congas');words('tam',102,'ad lib.');dynamics('tam',102,'mf')
for m in range(102,112):
    conga=seq('u:e. u:s r:s u:s u:e u:s u:s u:e u:e u:s u:s')
    for i,e in enumerate(conga):
        if e['pitch']=='u':e['display']='D5' if i in (4,5,6,8) else 'B4'
    put('tam',m,conga)
base={'v1':'G4','v2':'C4','va':'C4+G4','vc':'C3','cb':'C3'}
run={'v1':['Bb4','C5','Bb4','G4','F4'],'v2':['E4','F4','E4','C4','Bb3'],
'va':['E4+Bb4','F4+C5','E4+Bb4','C4+G4','Bb3+F4'],'vc':['E3','F3','E3','C3','Bb2'],'cb':['E3','F3','E3','C3','Bb2']}
for p,n in base.items():
    dynamics(p,102,'mf')
    for m in range(102,111):
        s=f'{n}:e.:acc {n}:s:acc r:q '
        if m in (104,108):s+='r:e. '+' '.join(f'{v}:s'+(':acc:ss' if i==0 else ':se' if i==4 else '') for i,v in enumerate(run[p]))
        else:s+='r:h'
        put(p,m,s)
words('va',102,'div.')
for m in (105,107,109):
    put('vo',m,'G4:q. F4:e F4:q r:e F4:e');lyrics('vo',m,['la']*4 if m!=109 else ['Wi','l','d','S'])
put('vo',106,'Ab4:e. Ab4:s Bb4:e. Ab4:s G4:q r:q');lyrics('vo',106,['la']*5)
put('vo',108,'Eb4:e. Eb4:s G4:e. Eb4:s D4:q r:q');lyrics('vo',108,['la']*5)
put('vo',110,'Ab4:e. Ab4:s Bb4:e. Ab4:s G4:q r:e Gb4:e');lyrics('vo',110,['c','ree','n','ba','roque','し'])
put('vo',111,'G4:e C5:e B4:e G4:e Ab4:e E4:e F4:e Db4:e');lyrics('vo',111,['ぜ','ん','の','せ','つ','り','な','の'])
put('v1',111,'r:e C6:e:acc B5:e:acc G5:e:acc Ab5:e:acc E5:e:acc F5:e:acc Db5:e:acc')
put('v2',111,'r:e C5:e:acc B4:e:acc G4:e:acc Ab4:e:acc E4:e:acc F4:e:acc Db4:e:acc')
put('va',111,'G3:e:st G4:e:acc F#4:e:acc D4:e:acc Eb4:e:acc B3:e:acc C4:e:acc Ab3:e:acc');words('va',111,'unis.')
for p in ('vc','cb'):put(p,111,'C3:e:st C4:e:acc B3:e:acc G3:e:acc Ab3:e:acc E3:e:acc F3:e:acc Db3:e:acc')
for p in base:dynamics(p,111,'f',2 if p in ('v1','v2') else 0)
CHECKPOINT=111
# ---- 结束：extend_111.py ----

# ---- 原录入段：extend_117.py ----
# PDF p.23 / printed22, mm.112–117.
TIME_CHANGES[112]=(3,4);REHEARSALS[112]='H'
lead={
112:seq('C5:e:st C6:q:acc C6:e:st')+tri('C6:s:ss Db6:s C6:s')+seq('Bb5:e:se:st'),
113:seq('Bb5:e:st Bb5:e:acc Ab5:s:ss Bb5:s Ab5:s G5:s F5:s E5:s F5:s G5:s:se'),
114:seq('F5:e.:acc:ss E5:s C5:q:se:ts C5:s:te G4:s:ss A4:s B4:s'),
115:seq('C5:s Db5:s E5:s F5:s G5:s Ab5:s B5:s C6:s Db6:s E6:s F6:s G6:s:se'),
116:seq('G6:e:acc')+tri('F#6:s:ss G6:s F#6:s:se')+seq('D6:q:ss:ts D6:e:te Db6:s C6:s'),
117:seq('G5:q.:se Db5:s:ss E5:s F5:s G5:s Ab5:s B5:s:se')}
def shift_octave(events,delta):
    ans=copy.deepcopy(events)
    for e in ans:
        if 'pitch' in e and e['pitch'] not in ('r','u','slash'):
            e['pitch']='+'.join(p[:-1]+str(int(p[-1])+delta) for p in e['pitch'].split('+'))
    return ans
for m,es in lead.items():
    put('fl',m,es);put('v1',m,es);put('xy',m,shift_octave(es,-1))
for p in ('fl','v1','xy'):dynamics(p,112,'f')
# Violin II has its own inner melody before doubling the oboe.
put('v2',112,seq('G4:e:st G5:q:acc G5:e:st')+tri('G5:s:ss Ab5:s G5:s')+seq('F5:e:se:st'))
put('v2',113,'F5:e:st F5:e:acc Eb5:s:ss F5:s Eb5:s Db5:s:se C5:s:ss B4:s C5:s Db5:s:se')
put('v2',114,'C5:e.:acc B4:s G4:q:ts G4:s:te D4:s:ss Eb4:s F#4:s:se')
put('ob',114,'r:h r:s D4:s:ss Eb4:s F#4:s');words('ob',114,'1.',9);dynamics('ob',114,'f',9)
inner={
115:seq('G4:s Ab4:s B4:s C5:s D5:s Eb5:s F#5:s G5:s Ab5:s B5:s C6:s D6:s:se'),
116:seq('r:q r:e G5:e:acc F5:s:ss E5:s F5:s G5:s:se'),
117:seq('F5:e:acc:ss')+tri('E5:s F5:s E5:s:se')+seq('C5:e A4:s:ss B4:s C5:s D5:s Eb5:s F#5:s:se')}
for m,es in inner.items():put('ob',m,es);put('v2',m,es)
dynamics('v2',112,'f')
for p in ('hn12','hn34'):
    put(p,113,'r:q r:s D4:s:acc Eb4:s:acc F4:s:acc G4:s:acc Ab4:s:acc B4:s:acc C5:s:acc');words(p,113,'a2',5);dynamics(p,113,'f',5)
    es=seq('D5:h:acc r:e C5:s:ss D5:s:se');es[0]['trill']=True;put(p,114,es)
    put(p,115,'G5:e.:ss F#5:s D5:h:se')
    put(p,116,seq('r:s D5:s:ss C5:s B4:s G4:q:se:ts')+sext('G4:s:te D4:s:ss E4:s F4:s E4:s D4:s:se'))
    put(p,117,'G4:q:acc C5:q:acc G4:q:acc')
for m in range(112,118):
    root='C' if m<=113 else 'Db' if m<=115 else 'D'
    put('bs',m,f'{root}2+{root}3:e.:acc C3+C4:s r:e C3+C4:e:st r:e C3+C4:e:ten')
    put('va',m,'C4:e.:acc G4:s r:e G4:e:st r:e G4:e:ten')
    for p in ('vc','cb'):put(p,m,f'{root}3:e.:acc C4:s r:e C4:e:st r:e C4:e:ten')
    es=seq('u:e. u:s u:s u:s u:s u:s u:e u:s u:s')
    for i,e in enumerate(es):e['display']='D5' if i in ((2,3,6) if m%2==0 else (2,3,6,7,8)) else 'B4'
    put('tam',m,es)
    put('gt',m,'slash:q slash:q slash:q')
for p in ('bs','va','vc','cb'):dynamics(p,112,'f')
for m,ch in ((112,'C5'),(114,'Dbmaj7'),(116,'D5')):direction('gt',m,'harmony',ch)
for m,s in {
112:'r:q. C4+G4+C5:q.',113:'Bb3+F4+Bb4:q. C4+G4+C5:q.',
114:'C4+F4+G4:q. Bb3+F4+Bb4:q.',115:'C4+F4+C5:q. G4+C5+G5:q.',
116:'F4+C5+F5:q. C5+F5+C6:q.',117:'G4+C5+G5:q. F4+C5+F5:q.'}.items():put('pf',m,s)
for start,ch in ((112,'C2+G2+C3'),(114,'Db2+Db3'),(116,'D2+D3')):
    put('pf',start,ch+':h.:ts',2);put('pf',start+1,ch+':h.:te',2)
dynamics('pf',112,'f')
put('vo',112,'D4:q r:q r:q');lyrics('vo',112,['ね'])
CHECKPOINT=117
# ---- 结束：extend_117.py ----

# ---- 原录入段：extend_122.py ----
# PDF p.24 / printed23, mm.118–122.
REHEARSALS[120]='H′'
lead2={118:seq('C6:e.:acc G5:s G5:e.:acc Bb5:s Bb5:e.:acc F5:s'),
119:seq('F5:e.:acc G5:s G5:e.:acc G5:s Ab5:s:ss B5:s C6:s E6:s:se'),
120:seq('F6:s:acc:ss E6:s:se F6:s:acc:ss E6:s C6:s:se F6:s:acc:ss E6:s:se F6:s:acc:ss E6:s C6:s:se F6:s:acc:ss E6:s:se'),
121:seq('F6:s:acc:ss E6:s C6:s:se F6:s:acc:ss E6:s:se F6:s:acc:ss E6:s C6:s:se F6:s:acc:ss E6:s F6:s G6:s:se'),
122:seq('F6:e.:acc:ss Eb6:t Db6:t C6:q.:se Bb5:s:acc:ss Ab5:s:se')}
for m,es in lead2.items():
    put('fl',m,es);put('v1',m,es);put('xy',m,shift_octave(es,-1))
    if m>=120:put('pic',m,es)
for p in ('pic','fl','ob','cl','xy'):dynamics(p,120,'f')
for p in ('ob','cl'):words(p,120,'a2')
for p in ('ob','v2'):
    put(p,118,'G5:e.:acc D5:s D5:e.:acc F5:s F5:e.:acc C5:s')
    put(p,119,'C5:e.:acc D5:s D5:e.:acc G4:s A4:s:ss B4:s C5:s E5:s:se')
    for m in (120,121):put(p,m,shift_octave(lead2[m],-1))
    put(p,122,'r:q F5:e.:acc:ss Eb5:t Db5:t C5:q:ts')
for m,s in {
120:'G5:s:acc:ss F#5:s:se G5:s:acc:ss F#5:s D5:s:se G5:s:acc:ss F#5:s:se G5:s:acc:ss F#5:s D5:s:se G5:s:acc:ss F#5:s:se',
121:'G5:s:acc:ss F#5:s D5:s:se G5:s:acc:ss F#5:s:se G5:s:acc:ss F#5:s D5:s:se G5:s:acc:ss F#5:s G5:s A5:s:se',
122:'G5:e.:acc:ss F#5:t Eb5:t D5:q.:se C5:s:acc:ss Bb4:s:se'}.items():put('cl',m,s)
put('bs',118,'Ab2:e.:acc Ab2+Ab3:s r:e Ab2+Ab3:e:st r:e Ab2+Ab3:e:ten')
put('bs',119,'Ab2:e.:acc Ab2+Ab3:s r:e Ab2+Ab3:e:st F2+F3:s:ss E2+E3:s Db2+Db3:s C2+C3:s:se')
for m in (120,121,122):
    root='Db' if m==122 else 'C'
    put('bs',m,f'{root}2+{root}3:e.:acc C3+C4:s r:e C3+C4:e:st C3+C4:s:ss Db3+Db4:s C3+C4:e:se:st')
for p in ('hn12','hn34'):
    put(p,118,'r:s D4:s:ss Eb4:s F4:s G4:s A4:s Bb4:s C5:s D5:q:se')
    put(p,119,'G4+G5:h.')
    put(p,121,'r:q r:s D4:s:acc Eb4:s:acc F4:s:acc G4:s:acc Ab4:s:acc B4:s:acc C5:s:acc');words(p,121,'a2',5);dynamics(p,121,'f',5)
    es=seq('D5:h:acc r:e C5:s:ss D5:s:se');es[0]['trill']=True;put(p,122,es)
for m in range(118,123):
    put('tam',m,[e for e in copy.deepcopy(data['tam'][112 if m%2==0 else 113][1]) if 'direction' not in e])
    put('gt',m,'slash:q slash:q slash:q')
for m,ch in ((118,'Abmaj7'),(120,'C5'),(122,'Dbmaj7')):direction('gt',m,'harmony',ch)
put('va',118,'C4:e.:acc G4:s r:e G4:e:st r:e G4:e:ten')
put('va',119,'C4:e.:acc G4:s r:e G4:e:st Ab4:s:ss G4:s F4:s E4:s:se')
for m in (120,121,122):put('va',m,'C4:e.:acc G4:s r:e G4:e:st G4:s:ss Ab4:s G4:e:se:st')
for p in ('vc','cb'):
    put(p,118,'Ab2:e.:acc Ab3:s r:e Ab3:e:st r:e Ab3:e:ten')
    put(p,119,'Ab2:e.:acc Ab3:s r:e Ab3:e:st F3:s:ss E3:s Db3:s C3:s:se')
    for m in (120,121,122):
        root='Db' if m==122 else 'C'
        put(p,m,f'{root}3:e.:acc C4:s r:e C4:e:st C4:s:ss Db4:s C4:e:se:st')
put('pf',118,'C4+F4+C5:q. Bb3+F4+Bb4:q.:ts')
put('pf',119,'Bb3+F4+Bb4:q.:te C4+Ab4:e G4:e F4:e')
for m in (120,121):put('pf',m,'r:q G3+C4+F4:q G3+C4+E4:q')
put('pf',122,'r:q G3+C4+G4:q G3+C4+F4:q')
put('pf',118,'Ab1+Ab2:h.:ts',2);put('pf',119,'Ab1+Ab2:h.:te',2)
for m in (120,121):put('pf',m,'C1+C2:h.',2)
put('pf',122,'Db1+Db2:h.',2)
CHECKPOINT=122
# ---- 结束：extend_122.py ----

# ---- 原录入段：extend_127.py ----
# PDF p.25 / printed24, mm.123–127.
lead3={123:seq('G5:e. F5:s F5:q:ts F5:s:te:ss G5:s Ab5:s B5:s:se'),
124:seq('C6:e G5:e Bb5:e:ss Ab5:s G5:s:se F5:e E5:e'),
125:seq('F5:s:ss G5:s F5:s E5:s Db5:s C5:s Bb4:s Ab4:s G4:s Ab4:s Bb4:s B4:s:se')}
for m,es in lead3.items():
    for p in ('pic','fl','v1'):put(p,m,es)
    put('xy',m,shift_octave(es,-1))
put('ob',123,'C5:e:te Bb4:s:acc Ab4:s G4:q:ts G4:s:te Db5+G5:s:ss Eb5+Ab5:s F#5+B5:s:se')
put('ob',124,'G5+C6:e C5+G5:e F5+Bb5:e:ss Eb5+Ab5:s Db5+G5:s:se C5+F5:e B4+E5:e')
put('ob',125,'C5+F5:s:ss Db5+G5:s C5+F5:s B4+E5:s Ab4+D5:s G4+C5:s F4+Bb4:s Eb4+Ab4:s Db4+G4:s Eb4+Ab4:s F4+Bb4:s F#4+B4:s:se')
put('v2',123,'C5:e:te Bb4:s:acc Ab4:s G4:q:ts G4:s:te Db5:s:ss Eb5:s F#5:s:se')
put('v2',124,'G5:e C5:e F5:e:ss Eb5:s Db5:s:se C5:e B4:e')
put('v2',125,'C5:s:ss Db5:s C5:s B4:s Ab4:s G4:s F4:s Eb4:s:se Db4:s:ss Eb4:s F4:s F#4:s:se')
put('cl',123,'A4:e. G4:s G4:q:ts G4:s:te:ss A4:s Bb4:s C#5:s:se')
put('cl',124,'D5:e A4:e C5:e:ss Bb4:s A4:s:se G4:e F#4:e')
put('cl',125,'G4:s:ss A4:s G4:s F#4:s Eb4:s D4:s C4:s Bb3:s A3:s Bb3:s C4:s C#4:s:se')
for m in (123,124,125):
    root='Db' if m==123 else 'D'
    put('bs',m,f'{root}2+{root}3:e.:acc C3+C4:s r:e C3+C4:e:st C3+C4:s:ss Db3+Db4:s C3+C4:e:se:st')
    put('va',m,'C4:e.:acc G4:s r:e G4:e:st G4:s:ss Ab4:s G4:e:se:st')
    for p in ('vc','cb'):put(p,m,f'{root}3:e.:acc C4:s r:e C4:e:st C4:s:ss Db4:s C4:e:se:st')
for p in ('hn12','hn34'):
    put(p,123,'F5:e.:ss D5:s G4+G5:h:se')
    put(p,124,seq('r:s D5:s:ss C5:s B4:s G4:q:se:ts')+sext('G4:s:te D4:s:ss E4:s F4:s E4:s D4:s:se'));words(p,124,'a2')
    put(p,125,'G4:q:acc C5:q:acc G4:q:acc')
put('bs',126,'Ab2:e.:acc G2+G3:s r:e G2+G3:e:st G2+G3:s:ss Ab2+Ab3:s G2+G3:e:se:st')
put('bs',127,'Ab2:e.:acc G2+G3:s r:e G2+G3:e:st Ab2+Ab3:s:ss G2+G3:s F2+F3:s E2+E3:s:se')
put('va',126,'G3:e.:acc C4:s r:e C4:e:st C4:s:ss Db4:s C4:e:se:st')
put('va',127,'G3:e.:acc C4:s r:e C4:e:st F4:s:ss E4:s Db4:s C4:s:se')
for p in ('vc','cb'):
    put(p,126,'Ab2:e.:acc G3:s r:e G3:e:st G3:s:ss Ab3:s G3:e:se:st')
    put(p,127,'Ab2:e.:acc G3:s r:e G3:e:st Ab3:s:ss G3:s F3:s E3:s:se')
put('xy',126,'D4:e Eb4:e D4:e G4:e F4:e A4:e')
put('xy',127,'G4:e C5:e B4:e Eb5:e D5:e G5:e')
put('v1',126,'C5:e Db5:s Db5:s C5:s C5:s F5:s F5:s E5:s E5:s Ab5:s Ab5:s')
put('v1',127,'G5:s G5:s C6:s C6:s B5:s B5:s Db6:s Db6:s C6:s C6:s F6:s F6:s')
put('v2',126,'G4:e Ab4:s Ab4:s G4:s G4:s C5:s C5:s B4:s B4:s Eb5:s Eb5:s')
put('v2',127,'Db5:s Db5:s G5:s G5:s F5:s F5:s Ab5:s Ab5:s G5:s G5:s C6:s C6:s')
for p in ('v1','v2'):words(p,126,'marc.')
put('tb',126,'G3+C4:h.');put('tb',127,'C4+Eb4:h.')
put('bt',126,'Eb3:h.');put('bt',127,'G3:h.')
put('tu',126,'Ab1:h.');put('tu',127,'Ab2:h.')
for p in ('tb','bt','tu','xy','v1','v2'):dynamics(p,126,'mf');wedge(p,126,'crescendo')
put('bd',127,'u:h.:tr:ls');dynamics('bd',127,'p');wedge('bd',127,'crescendo')
for m in range(123,128):
    put('tam',m,[e for e in copy.deepcopy(data['tam'][112 if m%2==0 else 113][1]) if 'direction' not in e])
    put('gt',m,'slash:q slash:q slash:q')
for m,ch in ((123,'Dbmaj7'),(124,'D5'),(126,'Abmaj7')):direction('gt',m,'harmony',ch)
for m,s in {123:'r:q G3+C4+G4:q G3+C4+F4:q',124:'r:q C4+G4+C5:q C4+G4:q',
125:'r:q G4+C5+G5:q F4+C5+F5:q',126:'r:q C5+G5+C6:q C5+G5:q',
127:'r:q Bb4+F5+Bb5:e Ab4+Ab5:e G4+G5:e F4+F5:e'}.items():put('pf',m,s)
for m,ch in ((123,'Db1+Db2'),(124,'D1+D2'),(125,'D1+D2'),(126,'Ab1+Ab2'),(127,'Ab1+Ab2')):put('pf',m,ch+':h.',2)
CHECKPOINT=127
# ---- 结束：extend_127.py ----

# ---- 原录入段：extend_133.py ----
# PDF p.26 / printed25, mm.128–133.
REHEARSALS[128]='I'
for p,ch in (('tb','C4+G4'),('bt','G3'),('tu','C2')):
    put(p,128,ch+':q. r:e r:q');wedge(p,128,'stop');dynamics(p,128,'f');wedge(p,128,'diminuendo');wedge(p,128,'stop',6)
put('bd',128,'u:q:ls r:q r:q');wedge('bd',128,'stop');dynamics('bd',128,'f')
put('cy',128,'u:h.:ls');words('cy',128,'Tam-tam');dynamics('cy',128,'f')
es=seq('u:e r:e r:q r:q');es[0]['display']='B4';put('tam',128,es)
es2=copy.deepcopy(es);es2[0]['display']='D5';putv('tam',128,2,es2)
put('xy',128,'E5:e:acc r:e r:q r:q');wedge('xy',128,'stop');dynamics('xy',128,'f')
put('v1',128,'E6:e.:acc r:s r:h');wedge('v1',128,'stop');dynamics('v1',128,'f')
put('v2',128,'C6:e.:acc r:s r:e C5:q.:ts');wedge('v2',128,'stop');dynamics('v2',128,'f');dynamics('v2',128,'mp',6)
put('v1',129,'r:q. F5:q.');dynamics('v1',129,'mp',6)
put('v1',130,'E5:h.:ts');put('v1',131,'E5:h.:te:ts')
for m in (129,130,131):put('v2',m,'C5:h.:te:ts')
for m in (128,129,130,131):put('va',m,'G4:h.'+(':ts' if m==128 else ':te:ts'))
dynamics('va',128,'mp')
for p,held,high in (('v1','E5','C6'),('v2','C5','G5')):
    put(p,132,f'{held}:e:te r:e {high}:e.:acc {high}:s {high}:q:acc:ts');words(p,132,'marc.',4)
    put(p,133,f'{high}:e:te r:e {high}:e.:acc {high}:s {high}:q:acc:ts')
put('va',132,'G4:q:te Ab4:q G4:q');put('va',133,'r:q Ab4:q G4:q:ts')
for p,n in (('tr1','D5'),('tr23','D4')):
    put(p,132,f'r:q {n}:e.:acc {n}:s {n}:q:acc:ts');dynamics(p,132,'mf',4)
    put(p,133,f'{n}:e:te r:e {n}:e.:acc {n}:s {n}:q:acc:ts')
words('tr23',132,'2.',4)
for m in range(128,134):
    for p in ('vc','cb'):put(p,m,'C3:q. Bb2:q.' if m%2==0 else 'G2:q. Db3:q.')
    put('pf',m,'C2+C3:q. Bb1+Bb2:q.' if m%2==0 else 'G1+G2:q. Db2+Db3:q.',2)
for p in ('vc','cb'):dynamics(p,128,'mp')
for m in (128,130):put('pf',m,'G3+C4+G4:q. G3+C4+G4:q.')
for m in (129,131):put('pf',m,'F3+C4+F4:q. Ab3+C4+Ab4:q.')
for m in (132,133):put('pf',m,'C4+G4+C5:q Ab4+C5+Ab5:q G4+C5+G5:q')
put('vo',128,'r:q G4:e G4:e F4:e Ab4:e');lyrics('vo',128,['う','つ','く','し'])
for m,syllables in {129:['き','マ','ド','モ','ワ'],130:['ゼル','そ','こ','に','や'],132:['か','さ','い','ご','ま'],133:['で','い','き','の','こ']}.items():
    put('vo',m,'G4:q G4:e G4:e F4:e Ab4:e');lyrics('vo',m,syllables)
put('vo',131,'G4:q C5:q B4:e Ab4:e');lyrics('vo',131,['せい','はあ','る','の'])
CHECKPOINT=133
# ---- 结束：extend_133.py ----

# ---- 原录入段：extend_138.py ----
# PDF p.27 / printed26, mm.134–138.
TIME_CHANGES[136]=(4,4);TEMPOS[136]=172;REHEARSALS[136]='J'
for p,old,new in (('tr1','D5','G5'),('tr23','D4','G4'),('v1','C6','F6'),('v2','G5','C6')):
    put(p,134,f'{old}:s:te r:e {new}:s:acc {new}:h:acc:ts');wedge(p,134,'crescendo',4)
    put(p,135,new+':h.:te');wedge(p,135,'stop',12)
put('va',134,'G4:s:te r:e F4:s:acc F4:h:acc:ts');words('va',134,'div.')
# The opening unison G4 is already encoded in voice 1; voice 2 divides afterward.
putv('va',134,2,[{'forward':True,'dur':Fraction(1)}]+seq('r:s r:e r:q r:e. C4:s:ts'))
put('va',135,'F4:h.:te');putv('va',135,2,seq('C4:h.:te'))
wedge('va',134,'crescendo',4);wedge('va',135,'stop',12)
for p in ('vc','cb'):
    put(p,134,'C3:e. Db3:s:acc Db3:h:acc:ts');put(p,135,'Db3:h.:te');wedge(p,134,'crescendo',4);wedge(p,135,'stop',12)
put('pf',134,'G4+C5+G5:e. F4+C5+F5:s F4+C5+F5:h')
put('pf',134,seq('C1+C2:e. Db1+Db2:s Db1+Db2:q')+sext('Db3:s:ss F3:s G3:s Bb3:s C4:s F4:s'),2)
put('pf',135,sext('G4:s Bb4:s C5:s F5:s G5:s Bb5:s')+seq('C6:q:acc:se r:q'))
put('pf',135,[{'forward':True,'dur':Fraction(12)}],2)
put('vo',134,'G4:e. F4:s F4:h:ts');lyrics('vo',134,['る','の','は'])
put('vo',135,'F4:h.:te');lyrics('vo',135,['ー'])
put('bd',135,'u:h.:tr:ls');dynamics('bd',135,'p');wedge('bd',135,'crescendo')
put('bd',136,'u:q:ls r:q r:h');dynamics('bd',136,'f');wedge('bd',136,'stop')
put('cy',136,'u:w:ls');dynamics('cy',136,'f');words('cy',136,'C.Cyms.')
put('ti',136,'C3:t:gr C3:t:gr C3:q r:q r:h');dynamics('ti',136,'f')
theme=seq('r:e C6:s:acc:ss Db6:s C6:e:se:st r:e G5:s:acc:ss Ab5:s G5:e:se:st C5:s:acc:ss Db5:s C5:e:se:st')
inner_theme=seq('r:e G5:s:acc:ss Ab5:s G5:e:se:st r:e D5:s:acc:ss Eb5:s D5:e:se:st G4:s:acc:ss Ab4:s G4:e:se:st')
clar_theme=seq('r:e D5+D6:s:acc:ss Eb5+Eb6:s D5+D6:e:se:st r:e A4+A5:s:acc:ss Bb4+Bb5:s A4+A5:e:se:st D4+D5:s:acc:ss Eb4+Eb5:s D4+D5:e:se:st')
for m in (136,137,138):
    for p in ('pic','fl','ob','v1'):put(p,m,theme)
    put('cl',m,clar_theme);put('xy',m,shift_octave(theme,-1));put('v2',m,inner_theme)
    put('cb',m,' '.join(['C3:e:st']*8))
for p in ('pic','fl','ob','cl','xy','v1','v2','va','vc','cb'):dynamics(p,136,'f')
words('ob',136,'a2');words('va',136,'unis.')
for m,notes in {136:'C4 C4 Eb4 D4 Eb4 C4 C4 Eb4',137:'D4 Eb4 C4 C4 Eb4 F4 Db4 C4',138:'C4 C4 Eb4 D4 Eb4 C4 C4 Eb4'}.items():put('va',m,' '.join(n+':e:st' for n in notes.split()))
for m,notes in {136:'C3 C3 G3 F#3 G3 C3 C3 G3',137:'F#3 G3 C3 C3 G3 Ab3 F3 Eb3',138:'C3 C3 G3 F#3 G3 C3 C3 G3'}.items():put('vc',m,' '.join(n+':e:st' for n in notes.split()))
put('vo',136,'r:q G4:q Gb4:q C4:q');lyrics('vo',136,['だ','れ','か'])
put('vo',137,'E4:q F4:q Db4:q B3:q');lyrics('vo',137,['が','だ','れ','か'])
put('vo',138,'C4:q r:e B3:e C4:e D4:e E4:e F4:e');lyrics('vo',138,['の','ち','と','な','り','に'])
CHECKPOINT=138
# ---- 结束：extend_138.py ----

# ---- 原录入段：extend_143.py ----
# PDF p.28 / printed27, mm.139–143.
REHEARSALS[142]='J′'
for p in ('pic','fl','ob','v1'):
    put(p,139,'G5:e:st r:e C6:q:acc B5:q:acc Ab5:q:acc')
    es=copy.deepcopy(theme);es[0]=seq('G5:e:st')[0];put(p,140,es)
    put(p,141,'r:e C6:s:acc:ss Db6:s C6:e:se:st r:e B4:s:acc:ss C5:s Db5:s E5:s F5:s G5:s Ab5:s B5:s:se')
put('cl',139,'A4+A5:e:st r:e D5+D6:q:acc C#5+C#6:q:acc Bb4+Bb5:q:acc')
es=copy.deepcopy(clar_theme);es[0]=seq('A4+A5:e:st')[0];put('cl',140,es)
put('cl',141,'r:e D5+D6:s:acc:ss Eb5+Eb6:s D5+D6:e:se:st r:e C#4+C#5:s:acc:ss D4+D5:s Eb4+Eb5:s F#4+F#5:s G4+G5:s A4+A5:s Bb4+Bb5:s C#5+C#6:s:se')
put('v2',139,'G4:e:st r:e C5:q:acc B4:q:acc Ab4:q:acc')
es=copy.deepcopy(inner_theme);es[0]=seq('G4:e:st')[0];put('v2',140,es)
put('v2',141,'r:e G5:s:acc:ss Ab5:s G5:e:se:st r:e F#4:s:acc:ss G4:s Ab4:s B4:s C5:s D5:s Eb5:s F#5:s:se')
put('xy',139,'G4:q C5:q:acc B4:q:acc Ab4:q:acc')
es=shift_octave(theme,-1);es[0]=seq('G4:e')[0];put('xy',140,es)
put('xy',141,'r:e C5:s:acc:ss Db5:s C5:e:se r:e r:h')
for m,notes in {139:'D4 Eb4 C4 C4 Eb4 F4 Db4 C4',140:'C4 C4 Eb4 D4 Eb4 C4 C4 Eb4',141:'D4 Eb4 C4 C4 Eb4 F4 Ab4 B4'}.items():put('va',m,' '.join(n+':e:st' for n in notes.split()))
for m,notes in {139:'F#3 G3 C3 C3 G3 Ab3 F3 Eb3',140:'C3 C3 G3 F#3 G3 C3 C3 G3',141:'F#3 G3 C3 C3 G3 Ab3 F3 Eb3'}.items():put('vc',m,' '.join(n+':e:st' for n in notes.split()))
for m in (139,140,141):put('cb',m,' '.join(['C3:e:st']*8))
for p in ('v1','v2','va','vc','cb'):wedge(p,141,'crescendo',8);wedge(p,142,'stop')
put('ti',141,'C3:w:tr');dynamics('ti',141,'p');wedge('ti',141,'crescendo')
put('ti',142,'C3:q r:q r:h');dynamics('ti',142,'ff');wedge('ti',142,'stop')
for m in (142,143):put('bd',m,'u:q r:q u:q r:q')
dynamics('bd',142,'ff')
for p in ('cy','tam'):put(p,142,'u:w:ls');dynamics(p,142,'f')
words('tam',142,'T-tam')
put('pic',142,'C6:e:acc:st r:e r:q r:h')
def refrain(n,opening=True,first=None):
    if opening:
        return seq((first or n)+':e:acc:st r:e')+tri(f'{n}:e:acc {n}:e {n}:e')+seq(f'{n}:q. r:e')
    return tri(f'{n}:e:acc {n}:e {n}:e')+seq(f'{n}:q:ts {n}:e:te r:e')+tri(f'{n}:e:acc {n}:e {n}:e')
for p,n in (('fl','C7'),('ob','G5+C6'),('cl','D5+D6'),('pf','C5+G5+C6'),('v1','C6'),('v2','G5'),('va','C5')):
    put(p,142,refrain(n,first='C6' if p=='fl' else None));put(p,143,refrain(n,False));dynamics(p,142,'ff')
    if p!='fl':words(p,142,'marc.',4)
for p,n in (('tr1','D6'),('tr23','D5+A5')):
    put(p,142,seq('r:q')+tri(f'{n}:e:acc {n}:e {n}:e')+seq(f'{n}:q. r:e'))
    put(p,143,refrain(n,False));dynamics(p,142,'ff',4)
for p in ('hn12','hn34'):
    put(p,142,'r:h G5:h:acc');put(p,143,'r:q G5:h:acc r:q');words(p,142,'a2',8);dynamics(p,142,'ff',8)
    for m in (142,143):
        for e in data[p][m][1]:
            if e.get('pitch')=='G5':e.setdefault('articulations',[]).append('falloff')
for p in ('bs','tb','bt','tu','vc','cb'):
    pitches={
    'bs':('C2+C3','Ab2+Ab3','G2+G3','Db2+Db3'),'tb':('C3+G3','Ab3+Eb4','G3+D4','Db3+Ab3'),
    'bt':('C2','Ab2','G2','Db2'),'tu':('C2','Ab2','G2','Db2'),
    'vc':('C3','Ab2','G2','Db3'),'cb':('C3','Ab2','G2','Db3')}[p]
    put(p,142,f'{pitches[0]}:h:acc {pitches[1]}:h:acc');put(p,143,f'{pitches[2]}:h:acc {pitches[3]}:h:acc');dynamics(p,142,'ff')
put('pf',142,'C2+C3:h:acc Ab1+Ab2:h:acc',2);put('pf',143,'G1+G2:h:acc Db2+Db3:h:acc',2)
for m in (142,143):put('gt',m,'slash:q slash:q slash:q slash:q')
for m,off,ch in ((142,0,'C5'),(142,8,'Ab5'),(143,0,'G5'),(143,8,'Db5')):direction('gt',m,'harmony',ch,off)
put('vo',139,'G4:e r:e C5:q B4:q Ab4:q');lyrics('vo',139,['く','と','な','れ'])
put('vo',140,'G4:q r:e C4:e G4:q Gb4:q');lyrics('vo',140,['ば','せ','い','を'])
put('vo',141,'C4:q E4:q F4:q Db4:q');lyrics('vo',141,['あ','き','ら','め'])
put('vo',142,'C4:e r:e G4:e Ab4:e G4:h');lyrics('vo',142,['て','い','き','る'])
put('vo',143,'G4:e Ab4:e G4:h G4:e Ab4:e');lyrics('vo',143,['い','き','ない','い','き'])
CHECKPOINT=143
# ---- 结束：extend_143.py ----

# ---- 原录入段：extend_149.py ----
# PDF p.29 / printed28. Complete first-song coverage through final bar149.
TEMPOS.update({148:160,149:169})
def full_riff(n):return seq(f'{n}:q. r:e')+tri(f'{n}:e:acc {n}:e {n}:e')+seq(f'{n}:q:ts')
def after_riff(n):return seq(f'{n}:e:te r:e')+tri(f'{n}:e:acc {n}:e {n}:e')+seq(f'{n}:q. r:e')
for p,n in (('fl','C7'),('ob','G5+C6'),('cl','D5+D6'),('tr1','D6'),('tr23','D5+A5'),('pf','C5+G5+C6'),('v1','C6'),('v2','G5'),('va','C5')):
    put(p,144,full_riff(n));put(p,145,after_riff(n))
for p in ('hn12','hn34'):
    put(p,144,'G5:h:acc r:q G5:q:acc:ts');put(p,145,'G5:q:te r:q G5:h:acc')
    for m,indices in ((144,[0]),(145,[0,2])):
        for i in indices:
            e=data[p][m][1][i];e['art']='accent';e.setdefault('articulations',['accent']).append('falloff')
for p,chs in {
'bs':['C2+C3','Gb2+Gb3','F2+F3','Db2+Db3'],
'tb':['C3+G3','Gb3+Db4','F3+C4','Db3+Ab3'],
'bt':['C2','Gb2','F2','Db2'],'tu':['C2','Gb2','F2','Db2'],
'vc':['C3','Gb2','F2','Db3'],'cb':['C3','Gb2','F2','Db3']}.items():
    put(p,144,f'{chs[0]}:h:acc {chs[1]}:h:acc');put(p,145,f'{chs[2]}:h:acc {chs[3]}:h:acc')
put('pf',144,'C2+C3:h:acc Gb1+Gb2:h:acc',2);put('pf',145,'F1+F2:h:acc Db2+Db3:h:acc',2)
for m in (144,145):put('bd',m,'u:q r:q u:q r:q');put('gt',m,'slash:q slash:q slash:q slash:q')
put('ti',144,'C3:q r:q r:h');dynamics('ti',144,'ff')
put('cy',144,'u:w:ls');dynamics('cy',144,'f')
for m,off,ch in ((144,0,'C5'),(144,8,'Gb5'),(145,0,'F5'),(145,8,'Db5')):direction('gt',m,'harmony',ch,off)
for m in (146,147):
    for p in ('pic','fl','v1'):put(p,m,'C6:e:acc:st r:e Ab6:q:acc G6:q:acc Db6:q:acc')
    put('ob',m,'C5:e:acc:st r:e Ab5:q:acc G5:q:acc Db5:q:acc')
    put('cl',m,'D4+D5:e:acc:st r:e Bb4+Bb5:q:acc A4+A5:q:acc Eb4+Eb5:q:acc')
    put('bs',m,'C2+C3:e:acc:st r:e Ab2+Ab3:q:acc G2+G3:q:acc Db2+Db3:q:acc')
    put('tb',m,'C3+G3:e:acc:st r:e Ab3+Eb4:q:acc G3+D4:q:acc Db3+Ab3:q:acc')
    for p in ('bt','tu'):put(p,m,'C2:e:acc:st r:e Ab2:q:acc G2:q:acc Db2:q:acc')
    for p,n in (('tr1','D6'),('tr23','D5+A5')):put(p,m,seq(f'{n}:q:acc')+tri(f'{n}:e {n}:e {n}:e')+seq(f'{n}:q:acc')+tri(f'{n}:e {n}:e {n}:e'))
    for p in ('hn12','hn34'):put(p,m,('r:q ' if m==146 else 'D4+G4:e:acc:st r:e ')+'Ab4+Eb5:q:acc G4+D5:q:acc E4+A4:q:acc')
    put('v2',m,'G5:e:acc:st r:e Eb6:q:acc D6:q:acc Ab5:q:acc')
    put('va',m,'C5:e:acc:st r:e Ab5:q:acc G5:q:acc Db5:q:acc')
    for p in ('vc','cb'):put(p,m,'C3:e:acc:st r:e Ab2:q:acc G2:q:acc Db3:q:acc')
    put('ti',m,'C3:q C3:q G2:q G2:q')
    for p in ('bd','cy'):put(p,m,'u:q u:q u:q u:q')
    put('gt',m,'slash:e:acc r:e slash:q:acc slash:q:acc slash:q:acc')
    for off,ch in ((0,'C5'),(4,'Ab5'),(8,'G5'),(12,'Db5')):direction('gt',m,'harmony',ch,off)
put('tam',146,'u:w:ls');dynamics('tam',146,'f')
put('pf',146,'C5+C6:e:acc:st r:e Ab4+Ab5:q:acc G4+G5:q:acc Db4+Db5:q:acc')
put('pf',147,'C4+C5:e:acc:st r:e Ab4+Ab5:q:acc G4+G5:q:acc Db5+Db6:q:acc')
put('pf',146,'C2+C3:e:acc:st r:e Ab1+Ab2:q:acc G1+G2:q:acc Db1+Db2:q:acc',2)
put('pf',147,'C1+C2:e:acc:st r:e Ab1+Ab2:q:acc G1+G2:q:acc Db1+Db2:q:acc',2)
for p in ('pf','vc','cb'):words(p,146,'marc.',4)
def cadence_hold(a,b,trem=False):return seq(f'{a}:e.:st {b}:s:acc {b}:h.:acc'+(':tr' if trem else ''))
for p,a,b,tr in [
('pic','C6','Bb5',False),('fl','C7','Bb6',False),('ob','C6','Bb5',False),('cl','D5+D6','C5+C6',False),
('bs','C2+C3','Db2+Db3',False),('tr1','D6','C6',False),('tr23','D5+A5','Eb5+G5',False),
('tb','C3+G3','F3+Bb3',False),('bt','C2','Db2',False),('tu','C2','Db2',False),
('pf','C5+G5+C6','Bb4+F5+Bb5',True),('v1','C6','Bb5',True),('v2','G5','F5',True),('va','C5','Bb4',True),
('vc','C3','Db3',True),('cb','C3','Db3',True),('ti','C3','F3',True)]:
    put(p,148,cadence_hold(a,b,tr));dynamics(p,148,'sfp',4);wedge(p,148,'crescendo',4);wedge(p,149,'stop')
put('pf',148,cadence_hold('C1+C2','Db1+Db2',True),2)
for p in ('hn12','hn34'):
    put(p,148,'G4:e:acc:st r:e r:q G5:h:acc')
    putv(p,148,2,seq('D4:e.:acc:st C5:s:acc C5:h.:acc'))
    dynamics(p,148,'sfp',4);wedge(p,148,'crescendo',4);wedge(p,149,'stop')
for p in ('bd','cy'):put(p,148,'u:q r:q r:h')
put('tam',148,'r:q u:h.:ls');dynamics('tam',148,'ff',4)
put('gt',148,'slash:e.:acc slash:s:acc slash:h.:acc');direction('gt',148,'harmony','C5');direction('gt',148,'harmony','Bbm/Db',4)
def ending(notes):
    ns=notes.split();es=tri(' '.join(n+':e:acc' for n in ns[:3]))+tri(' '.join(n+':e:acc' for n in ns[3:6]))+seq(ns[6]+':e r:e r:q')
    es[6]['art']='strong-accent';es[6]['articulations']=['strong-accent'];return es
for p,ns in {
'pic':'B5 Ab5 G5 F5 E6 Db6 C6','fl':'B6 Ab6 G6 F6 E6 Db6 C6','ob':'B5 Ab5 G5 F5 E5 Db5 C5',
'cl':'C#5+C#6 Bb4+Bb5 A4+A5 G4+G5 F#4+F#5 Eb4+Eb5 D4+D5',
'bs':'B2+B3 Ab2+Ab3 G2+G3 F2+F3 E2+E3 Db2+Db3 C2+C3',
'hn12':'F#4+F#5 Eb4+Eb5 D4+D5 C4+C5 B3+B4 Ab3+Ab4 G3+G4',
'hn34':'F#4+F#5 Eb4+Eb5 D4+D5 C4+C5 B3+B4 Ab3+Ab4 G3+G4',
'tr1':'C#6 Bb5 A5 G5 F#5 Eb5 D5',
'tr23':'C#5+C#6 Bb4+Bb5 A4+A5 G4+G5 F#4+F#5 Eb4+Eb5 D4+D5',
'tb':'B3 Ab3 G3 F3 E3 Db3 C3','bt':'B2 Ab2 G2 F2 E2 Db2 C2','tu':'B2 Ab2 G2 F2 E2 Db2 C2',
'xy':'B5 Ab5 G5 F5 E5 Db5 C5',
'pf':'B5+B6 Ab5+Ab6 G5+G6 F5+F6 E5+E6 Db5+Db6 C5+C6',
'v1':'B6 Ab6 G6 F6 E6 Db6 C6','v2':'B5 Ab5 G5 F5 E5 Db5 C5','va':'B4 Ab4 G4 F4 E4 Db4 C4',
'vc':'B3 Ab3 G3 F3 E3 Db3 C3','cb':'B3 Ab3 G3 F3 E3 Db3 C3',
'gt':'B4 Ab4 G4 F4 E4 Db4 slash'}.items():put(p,149,ending(ns));dynamics(p,149,'ff')
put('pf',149,ending('B2+B3 Ab2+Ab3 G2+G3 F2+F3 E2+E3 Db2+Db3 C2+C3'),2)
words('gt',149,'N.C.');direction('gt',149,'harmony','C5',8)
put('ti',149,'r:h C3:e:gr C3:q:acc r:q');dynamics('ti',149,'ff',8)
put('bd',149,tri('u:e u:e u:e')+tri('u:e u:e u:e')+seq('u:q r:q'));dynamics('bd',149,'ff')
put('cy',149,'r:h u:q r:q')
put('vo',144,'G4:h G4:e Ab4:e G4:q:ts');lyrics('vo',144,['ない','い','き','る'])
put('vo',145,'G4:q:te G4:e Ab4:e G4:h');lyrics('vo',145,['ー','い','き','ない'])
put('vo',146,'G4:e Ab4:e G4:h.:ts');lyrics('vo',146,['い','き','たい'])
put('vo',147,'G4:w:te');lyrics('vo',147,['ー'])
CHECKPOINT=149
# ---- 结束：extend_149.py ----

def E(parent,tag,content=None,**a):
    e=X.SubElement(parent,tag,{k.replace('_','-'):str(v) for k,v in a.items()})
    if content is not None:e.text=str(content)
    return e


# Visual reproof 2026-12-02: confirmed against PDF pages 5–29.
VISUAL_REPROOF = [('v1', [18], 1, {'E4': 'Eb4'}), ('tb', [29], 1, {'E3': 'Eb3'}), ('bt', [29], 1, {'E2': 'Eb2'}), ('tu', [29], 1, {'E2': 'Eb2'}), ('hn12', [34], 1, {'E5': 'Eb5'}), ('hn12', [56, 57, 59], 1, {'E4': 'Eb4'}), ('hn34', [34], 1, {'E5': 'Eb5'}), ('hn34', [56, 57, 59], 1, {'E4': 'Eb4'}), ('v2', [79, 80, 81, 82], 1, {'E4': 'Eb4'}), ('pf', [90, 91, 92], 1, {'D5': 'Db5'}), ('pf', [90, 91, 92], 2, {'D4': 'Db4'}), ('fl', [114], 1, {'A4': 'Ab4'}), ('v1', [114], 1, {'A4': 'Ab4'}), ('xy', [114], 1, {'A3': 'Ab3'}), ('hn12', [116], 1, {'E4': 'Eb4'}), ('hn34', [116], 1, {'E4': 'Eb4'}), ('ob', [117, 119], 1, {'A4': 'Ab4'}), ('v2', [117, 119], 1, {'A4': 'Ab4'}), ('cl', [122], 1, {'F#5': 'F5'}), ('hn12', [124], 1, {'E4': 'Eb4'}), ('hn34', [124], 1, {'E4': 'Eb4'}), ('ob', [125], 1, {'D5': 'Db5'}), ('vo', [137, 138, 141], 1, {'E4': 'Eb4'}), ('hn12', [146, 147], 1, {'E4': 'Eb4'}), ('hn34', [146, 147], 1, {'E4': 'Eb4'})]
for _part,_bars,_staff,_mapping in VISUAL_REPROOF:
    for _bar in _bars:
        for _event in data[_part][_bar][_staff]:
            if 'pitch' in _event:
                _event['pitch'] = '+'.join(_mapping.get(_p,_p) for _p in _event['pitch'].split('+'))

def make_score():
    root=X.Element('score-partwise',version='4.0');w=E(root,'work');E(w,'work-title','wi(l)d-screen baroque')
    ident=E(root,'identification')
    for role,t in [('composer','Keita MIYOSHI'),('lyricist','Kanata NAKAMURA'),('arranger','Orchestrated by Ryunosuke KASAI')]:E(ident,'creator',t,type=role)
    enc=E(ident,'encoding');E(enc,'software','Manual visual transcription; MusicXML serializer')
    E(enc,'encoding-description',f'Manual transcription draft, all {CHECKPOINT} measures. Source PDF pages 5–29. Visual reproof completed 2026-12-02; native file consistency checked. Live playback review pending.')
    defaults=E(root,'defaults');scale=E(defaults,'scaling');E(scale,'millimeters',4);E(scale,'tenths',40)
    page=E(defaults,'page-layout');E(page,'page-height',2970);E(page,'page-width',2100)
    mar=E(page,'page-margins',type='both')
    for t in ['left-margin','right-margin','top-margin','bottom-margin']:E(mar,t,100)
    pl=E(root,'part-list')
    group_start={0:('Woodwinds',1),5:('Brass',2),12:('Percussion',3),21:('Strings',4)}
    group_end={4:1,11:2,16:3,25:4}
    for i,(pid,name,short,clefs,key,program,tr) in enumerate(PARTS):
        if i in group_start:
            label,num=group_start[i];g=E(pl,'part-group',type='start',number=num);E(g,'group-symbol','bracket');E(g,'group-barline','yes')
        sp=E(pl,'score-part',id=pid);E(sp,'part-name',name);E(sp,'part-abbreviation',short)
        si=E(sp,'score-instrument',id=pid+'-I');E(si,'instrument-name',name)
        mi=E(sp,'midi-instrument',id=pid+'-I')
        if key is None:E(mi,'midi-channel',10)
        E(mi,'midi-program',program)
        if key is None:E(mi,'midi-unpitched',{'bd':36,'cy':50,'tam':53}[pid])
        if pid=='xy':
            si=E(sp,'score-instrument',id=pid+'-X');E(si,'instrument-name','Xylophone')
            mi=E(sp,'midi-instrument',id=pid+'-X');E(mi,'midi-program',14)
        for child in list(sp.findall('midi-instrument')):
            sp.remove(child);sp.append(child)
        if i in group_end:E(pl,'part-group',type='stop',number=group_end[i])
    for pid,name,short,clefs,key,program,tr in PARTS:
        part=E(root,'part',id=pid)
        for m in range(1,CHECKPOINT+1):
            bar=E(part,'measure',number=m)
            beats,beat_type=TIME_CHANGES[max(k for k in TIME_CHANGES if k<=m)]
            concert_key=KEY_CHANGES[max(k for k in KEY_CHANGES if k<=m)]
            measure_key=key if key in (None,0) else key+concert_key+3
            bar_units=Fraction(beats*16,beat_type);bar_duration=int(bar_units*210)
            if m in (1,6,10,15,20,25,30,36,41,46,51,56,60,65,70,75,78,81,85,89,93,97,102,107,112,118,123,128,134,139,144):
                pr=E(bar,'print',**({'new-system':'yes'} if m>1 else {}))
            if m==1:
                a=E(bar,'attributes');E(a,'divisions',840)
                if key is not None:k=E(a,'key');E(k,'fifths',key)
                tm=E(a,'time');E(tm,'beats',beats);E(tm,'beat-type',beat_type)
                if len(clefs)>1:E(a,'staves',len(clefs))
                for st,c in enumerate(clefs,1):
                    clef=E(a,'clef',**({'number':st} if len(clefs)>1 else {}));E(clef,'sign',c if c=='percussion' else c[0])
                    if c!='percussion':E(clef,'line',c[1])
                    if c=='percussion':sd=E(a,'staff-details');E(sd,'staff-lines',1)
                if tr:
                    t=E(a,'transpose');E(t,'diatonic',tr[0]);E(t,'chromatic',tr[1])
                    if tr[2]:E(t,'octave-change',tr[2])
            if m in TIME_CHANGES and m!=1:
                a=E(bar,'attributes');tm=E(a,'time');E(tm,'beats',beats);E(tm,'beat-type',beat_type)
            if m in KEY_CHANGES and m!=1 and key not in (None,0):
                a=E(bar,'attributes');k=E(a,'key');E(k,'fifths',measure_key)
            if pid=='xy' and m==9:
                a=E(bar,'attributes');t=E(a,'transpose');E(t,'diatonic',0);E(t,'chromatic',0);E(t,'octave-change',1)
            if pid=='tam' and m==102:
                a=E(bar,'attributes');sd=E(a,'staff-details');E(sd,'staff-lines',2)
            if pid=='tam' and m==142:
                a=E(bar,'attributes');sd=E(a,'staff-details');E(sd,'staff-lines',1)
            if pid=='pic' and m in REHEARSALS:
                d=E(bar,'direction',placement='above');E(E(d,'direction-type'),'rehearsal',REHEARSALS[m])
            if pid=='pic' and m in TEMPOS:
                d=E(bar,'direction',placement='above');met=E(E(d,'direction-type'),'metronome');E(met,'beat-unit','quarter');E(met,'per-minute',TEMPOS[m]);E(d,'sound',tempo=TEMPOS[m])
            lanes=[]
            for st in range(1,len(clefs)+1):
                primary=data[pid][m][st]
                extra=[(st,v,events) for (p_id,bar_no,staff_no,v),events in EXTRA_VOICES.items() if (p_id,bar_no,staff_no)==(pid,m,st)]
                if extra and not any('direction' not in e for e in primary):
                    # Directions without notes belong to the first real voice;
                    # do not insert an overlapping full-measure rest.
                    es_st,es_voice,es_events=extra[0]
                    lanes.append((es_st,es_voice,primary+es_events));lanes.extend(extra[1:])
                else:
                    lanes.append((st,st,primary));lanes.extend(extra)
            for lane_index,(st,voice,es) in enumerate(lanes):
                if lane_index:bk=E(bar,'backup');E(bk,'duration',bar_duration)
                # Directions are inserted at measure start with explicit offsets.
                for ev in es:
                    if 'direction' not in ev:continue
                    kind=ev['direction'];v=ev['value'];off=ev['offset']*210
                    if kind=='harmony':
                        chord_name,*bass_name=v.split('/');d=E(bar,'harmony');rr=E(d,'root');E(rr,'root-step',chord_name[0])
                        if len(chord_name)>1 and chord_name[1] in 'b#':E(rr,'root-alter',-1 if chord_name[1]=='b' else 1)
                        suffix=chord_name[2:] if len(chord_name)>1 and chord_name[1] in 'b#' else chord_name[1:]
                        kval={'5':'power','7':'dominant','':'major','m':'minor','maj7':'major-seventh','m7':'minor-seventh'}[suffix]
                        E(d,'kind',kval,text=suffix)
                        if bass_name:
                            bass=E(d,'bass');E(bass,'bass-step',bass_name[0][0])
                            if len(bass_name[0])>1:E(bass,'bass-alter',-1 if bass_name[0][1]=='b' else 1)
                        E(d,'offset',int(off));continue
                    d=E(bar,'direction',placement='below' if kind in ('dynamics','wedge') else 'above');dt=E(d,'direction-type')
                    if kind=='dynamics':E(E(dt,'dynamics'),v)
                    elif kind=='wedge':E(dt,'wedge',type=v,number=1)
                    else:E(dt,'words',v)
                    if off:E(d,'offset',int(off))
                    if len(clefs)>1:E(d,'staff',st)
                notes=[e for e in es if 'direction' not in e]
                if not notes and pid=='hp' and m==13 and st==1:
                    fw=E(bar,'forward');E(fw,'duration',bar_duration);continue
                if not notes:
                    n=E(bar,'note');E(n,'rest',measure='yes');E(n,'duration',bar_duration)
                    E(n,'voice',voice)
                    if len(clefs)>1:E(n,'staff',st)
                    continue
                total=sum((e['dur'] for e in notes if not e.get('grace') and 'dur' in e),Fraction(0))
                assert total==bar_units,(pid,m,st,total,bar_units)
                # Accidental state follows key signature, then each written pitch.
                defaults_acc={x:0 for x in 'CDEFGAB'}
                if measure_key is not None:
                    for x in ('BEADGCF'[:abs(measure_key)] if measure_key<0 else 'FCGDAEB'[:measure_key]):defaults_acc[x]=-1 if measure_key<0 else 1
                accs={}
                for ev in notes:
                    if ev.get('clef'):
                        cc=E(E(bar,'attributes'),'clef',number=st);E(cc,'sign',ev['clef'][0]);E(cc,'line',ev['clef'][1]);continue
                    if ev.get('forward'):
                        fw=E(bar,'forward');E(fw,'duration',int(ev['dur']*210));E(fw,'voice',voice);E(fw,'staff',st);continue
                    pitches=ev['pitch'].split('+')
                    for j,pitch in enumerate(pitches):
                        n=E(bar,'note')
                        if ev.get('grace'):E(n,'grace',slash='yes')
                        if j:E(n,'chord')
                        if pitch=='r':E(n,'rest')
                        elif pitch in ('u','slash'):
                            u=E(n,'unpitched');display=ev.get('display','B4');E(u,'display-step',display[0]);E(u,'display-octave',display[1])
                        else:
                            step,alter,octv=re.fullmatch(r'([A-G])([b#]?)(\d)',pitch).groups();alter={'':0,'b':-1,'#':1}[alter]
                            p=E(n,'pitch');E(p,'step',step)
                            if alter:E(p,'alter',alter)
                            E(p,'octave',octv)
                        if not ev.get('grace'):E(n,'duration',int(ev['dur']*210))
                        for flag,typ in [('tie_stop','stop'),('tie_start','start')]:
                            if ev.get(flag):E(n,'tie',type=typ)
                        if pid=='xy':E(n,'instrument',id='xy-X' if m>=9 else 'xy-I')
                        E(n,'voice',voice)
                        E(n,'type',ev['type'])
                        if ev['dot']:E(n,'dot')
                        if pitch not in ('r','u','slash'):
                            previous=accs.get((step,octv),defaults_acc[step])
                            if alter!=previous:E(n,'accidental',{-1:'flat',0:'natural',1:'sharp'}[alter])
                            accs[(step,octv)]=alter
                        if ev.get('tuplet'):
                            tm=E(n,'time-modification');E(tm,'actual-notes',ev['tuplet'][0]);E(tm,'normal-notes',ev['tuplet'][1])
                        if ev.get('notehead'):E(n,'notehead',ev['notehead'])
                        elif pitch=='slash' and not ev.get('scratch'):E(n,'notehead','slash')
                        if len(clefs)>1:E(n,'staff',ev.get('staff',st))
                        notations=[]
                        for flag,typ in [('tie_stop','stop'),('tie_start','start'),('let_ring','let-ring')]:
                            if ev.get(flag):notations.append(('tied',{'type':typ},None))
                        if j==0:
                            for flag,typ in [('slur_stop','stop'),('slur_start','start')]:
                                if ev.get(flag):notations.append(('slur',{'type':typ,'number':'1'},None))
                        if notations or ev.get('art') or ev.get('trem') or ev.get('trill') or ev.get('stopped') or ev.get('gliss_start') or ev.get('gliss_stop') or ev.get('tuplet_start') or ev.get('tuplet_stop'):
                            nn=E(n,'notations')
                            for tag,atts,txt in notations:E(nn,tag,txt,**atts)
                            if ev.get('gliss_start'):E(nn,'glissando' if pid=='gt' else 'slide','' if pid=='gt' else 'gliss.',type='start',number=1,line_type='wavy' if pid=='gt' else 'solid')
                            if ev.get('gliss_stop'):E(nn,'glissando' if pid=='gt' else 'slide',type='stop',number=1)
                            if ev.get('art') and j==0:
                                ar=E(nn,'articulations')
                                for art in ev.get('articulations',[ev['art']]):E(ar,art)
                            if ev.get('trem') and j==0:E(E(nn,'ornaments'),'tremolo',ev['trem'],type='single')
                            if ev.get('trill') and j==0:E(E(nn,'ornaments'),'trill-mark')
                            if ev.get('stopped') and j==0:E(E(nn,'technical'),'stopped')
                            if ev.get('tuplet_start') and j==0:E(nn,'tuplet',type='start',number=1)
                            if ev.get('tuplet_stop') and j==0:E(nn,'tuplet',type='stop',number=1)
                        if ev.get('lyric') and j==0:E(E(n,'lyric',number=1),'text',ev['lyric'])
                if pid=='vo' and m==CHECKPOINT:pass
            if m==149:E(E(bar,'barline',location='right'),'bar-style','light-heavy')
    from round2_instruments import refine_musicxml
    return refine_musicxml(root,1)
if __name__=='__main__':
    root=make_score();X.indent(root,space='  ')
    path=OUT/'01_wild-screen-baroque.musicxml'
    X.ElementTree(root).write(path,encoding='utf-8',xml_declaration=True)
    print(f'{path}: {len(PARTS)} parts, {sum(len(p[3]) for p in PARTS)} staves, {CHECKPOINT} measures. All voice durations checked.')
