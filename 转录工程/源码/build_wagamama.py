"""Manual visual transcription, song 02, source PDF p.31 onward."""
from pathlib import Path
exec((Path(__file__).parent/'musicxml_core.py').read_text())
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'中间产物'/'重建输出'
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True)
TITLE='わがままハイウェイ'
CREATORS=[('composer','Naoki TANI'),('lyricist','Kanata NAKAMURA'),('arranger','Additional orchestration by Ryunosuke KASAI')]
N=223;CHECKPOINT=223;BASE_KEY=-6
FINAL_BAR=223
DESCRIPTION='Complete first-pass manual transcription, measures 1–223, source PDF pp.31–56. Visual reproof completed 2026-12-02; native file consistency checked. Live playback review pending. All pitches are written pitches.'
PARTS=[
('pic','Piccolo','Picc.',['G2'],-6,73,(0,0,1)),('fl','Flute','Fl.',['G2'],-6,74,None),
('ob','Oboe 1,2','Ob.1,2',['G2'],-6,69,None),('cl','Clarinet 1,2 in B♭','Cl.1,2',['G2'],-4,72,(-1,-2,0)),
('bs','Bassoon 1,2','Bsn.1,2',['F4'],-6,71,None),
('hn12','Horn 1,2 in F','Hrn.1,2',['G2'],-5,61,(-4,-7,0)),('hn34','Horn 3,4 in F','Hrn.3,4',['G2'],-5,61,(-4,-7,0)),
('tr1','Trumpet 1 / Flugelhorn in B♭','Trp.1',['G2'],-4,57,(-1,-2,0)),('tr23','Trumpet 2,3 in B♭','Trp.2,3',['G2'],-4,57,(-1,-2,0)),
('tb','Trombone 1,2','Trb.1,2',['F4'],-6,58,None),('bt','Bass Trombone','B.Trb.',['F4'],-6,58,None),('tu','Tuba','Tub.',['F4'],-6,59,None),
('ti','Timpani','Timp.',['F4'],0,48,None),('bd','Bass Drum','B.D.',['percussion'],None,117,None),
('cy','Crash Cymbals / Suspended Cymbal','C.Cyms.',['percussion'],None,120,None),('tam','Vibraslap','V.Slap',['percussion'],None,119,None),
('xy','Glockenspiel / Vibraphone','Glock.',['G2'],-6,10,(0,0,2)),
('hp','Harp','Hp.',['G2','F4'],-6,47,None),('pf','Piano','Pf.',['G2','F4'],-6,1,None),('gt','Electric Guitar','E.Gt.',['G2'],-6,30,(0,0,-1)),
('vo1','Vocal 1（花柳 香子）','Vo.1',['G2'],-6,54,None),('vo2','Vocal 2（石動 双葉）','Vo.2',['G2'],-6,54,None),
('v1','Violin I','Vln.I',['G2'],-6,49,None),('v2','Violin II','Vln.II',['G2'],-6,49,None),
('va','Viola','Vla.',['C3'],-6,49,None),('vc','Violoncello','Vc.',['F4'],-6,49,None),('cb','Contrabass','Cb.',['F4'],-6,49,(0,0,-1))]
GROUP_START={0:('Woodwinds',1),5:('Brass',2),12:('Percussion',3),22:('Strings',4)}
GROUP_END={4:1,11:2,16:3,26:4};PERCUSSION_MIDI={'bd':36,'cy':50,'tam':59}
TIME_CHANGES={1:(4,4)};KEY_CHANGES={1:-6};TEMPOS={1:107};REHEARSALS={1:'A'};SYSTEMS={1}
data={p[0]:{m:{st:[] for st in range(1,len(p[3])+1)} for m in range(1,N+1)} for p in PARTS}
# First source page: measures 1–5.
for p in ('pic','fl'):
    put(p,1,seq('r:h r:q')+sept('Eb5:s:ss F5:s Gb5:s Ab5:s Bb5:s C6:s D6:s:se'));dynamics(p,1,'f',12)
    es=seq('Eb6:w');es[0]['trill']=True;put(p,2,es);wedge(p,2,'diminuendo');wedge(p,2,'stop',16)
put('cl',1,seq('r:h r:q')+sept('F4:s:ss G4:s Ab4:s Bb4:s C5:s D5:s E5:s:se'));dynamics('cl',1,'f',12)
for p,n in (('ob','Eb5'),('cl','F5')):
    es=seq(n+':w');es[0]['trill']=True;put(p,2,es);wedge(p,2,'diminuendo');wedge(p,2,'stop',16)
dynamics('ob',2,'f')
for p,n in (('bs','Eb2+Bb2'),('tb','Gb3+Bb3'),('bt','Eb3'),('tu','Eb2')):
    put(p,1,n+':w:acc:ts');put(p,2,n+':w:te');dynamics(p,1,'f');wedge(p,1,'diminuendo');wedge(p,2,'stop',16)
for p in ('hn12','hn34'):
    es=seq('r:q F4:q:acc F5:h:acc');es[1]['gliss_start']=True;es[2]['gliss_stop']=True;put(p,2,es);dynamics(p,2,'f',4);words(p,2,'a2',4)
for p,o,d in (('tr1',5,'ff'),('tr23',4,'f')):
    put(p,1,f'F{o}:q:ten G{o}:e:ten Ab{o}:e:ten F{o}:h:ten:ts');put(p,2,f'F{o}:w:te:ten')
    dynamics(p,1,d);wedge(p,1,'diminuendo');wedge(p,2,'stop',16);words(p,1,'vibrato',12)
words('tr1',1,'Trumpet');words('tr23',1,'a2')
put('ti',1,'Eb3:t:gr Eb3:t:gr Eb3:q r:q r:h');dynamics('ti',1,'f')
put('bd',1,'u:q:ls r:q r:h');dynamics('bd',1,'f')
for p in ('cy','tam'):put(p,1,'u:w:ls');dynamics(p,1,'f')
words('cy',1,'Crash Cymbals')
for p in ('pf','gt'):
    put(p,1,'slash:w:ts');put(p,2,'slash:w:te');direction(p,1,'harmony','Ebm')
    for m in (3,4,5):put(p,m,'slash:q slash:q slash:q slash:q')
    direction(p,3,'harmony','Ebm')
for m in range(1,6):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
words('pf',3,'Backing（演歌風）')
for p,n in (('v1','Bb4'),('v2','Gb4'),('va','Bb3'),('vc','Eb2'),('cb','Eb3')):
    put(p,1,n+':w:tr:acc:ts');put(p,2,n+':w:tr:te');dynamics(p,1,'f');wedge(p,1,'diminuendo');wedge(p,2,'stop',16)
put('v1',2,'Bb4:h.:tr:te Bb4:e:ten Db5:e:ten');wedge('v1',2,'stop',12);dynamics('v1',2,'mf',12)
put('v2',2,'Gb4:h.:tr:te Gb4:e:ten Ab4:e:ten');wedge('v2',2,'stop',12);dynamics('v2',2,'mf',12)
put('v1',3,'Eb5:w:ten:ts');put('v1',4,'Eb5:h:te:ts Eb5:e:te:ten:ts Eb5:s:te F5:s Gb5:s:ss F5:s Eb5:s Db5:s');put('v1',5,'Eb5:w:se')
put('v2',3,'Ab4:w:ten:ts');put('v2',4,'Ab4:h:te:ts Ab4:e:te:ten:ts Ab4:s:te Bb4:s Cb5:s:ss Bb4:s Ab4:s Bb4:s');put('v2',5,'Cb5:w:se')
for m in (3,4,5):
    put('va',m,'Bb3:e:acc:st Bb3:e:st r:e Bb3:e:acc:st Bb3:e:st r:e '+('Bb3:s:acc:st Bb3:s:st Bb3:s:st Bb3:s:st' if m<5 else 'Bb3:s:acc:st Ab3:s:st Gb3:s:st F3:s:st'))
    put('vc',m,'Eb2:e:acc:st Eb2:e:st r:e Eb2:e:acc:st Eb2:e:st r:e Eb2:s:acc:st Eb2:s:st Eb2:s:st Eb2:s:st')
    put('cb',m,'Eb3:q r:e Eb3:e:ls r:q r:q')
for p in ('va','vc','cb'):dynamics(p,3,'mf')
words('cb',3,'pizz.')
# ---- 原录入段：02_extend_12.py ----
"""Source PDF32, upper system, measures 6–12; manually read."""
SYSTEMS.add(6)
put('tr1',6,'r:q C4:q:ten Ab4:q:ten G4:q:ten');words('tr1',6,'solo',4);dynamics('tr1',6,'f',4)
put('tr1',7,'F4:q. C5:e:ts C5:h:te:ts')
put('tr1',8,'C5:h:te r:q r:e Bb4:s:ss C5:s:se')
put('tr1',9,'Db5:q. Bb4:e:ts Bb4:h:te:ts')
put('tr1',10,'Bb4:h:te r:q Ab4:e:ss G4:e:se')
put('tr1',11,'Ab4:q. C5:e:ts C5:h:te:ts')
put('tr1',12,'C5:h:te C5:e.:ten Db5:s:ten:ts Db5:e:te:ten Eb5:e:ten')
for p,o in (('fl',6),('ob',5)):
    put(p,10,f'r:q Gb{o}:q:ss F{o}:q Eb{o}:q');put(p,11,f'Db{o}:h.:se r:q');dynamics(p,10,'mf',4);words(p,10,'1.',4)
for p in ('pf','gt'):
    for m in range(6,13):put(p,m,'slash:q slash:q slash:q slash:q')
    for m,c in ((9,'Abm7'),(11,'Db7'),(12,'Bdim7')):direction(p,m,'harmony',c)
for m in range(6,13):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('v1',6,'Bb4:q:ss Ab4:e Gb4:e:ts Gb4:h:te:se')
put('v2',6,'Eb4:q.:ss Db4:e:ts Db4:h:te:se')
put('va',6,'Gb3:q:ss Ab3:e Bb3:e:ts Bb3:h:te:se')
put('vc',6,'Eb2:q.:ss Bb2:e Eb3:h:se')
put('cb',6,'Eb3:q r:e Eb3:e:ls r:q r:q')
for p in ('v1','v2','va','vc'):wedge(p,6,'diminuendo');wedge(p,6,'stop',16)
def rhythm7(n,tail=None,short=False):
    start=f'{n}:e:acc:st {n}:e:st r:e {n}:e:acc:st {n}:e:st r:e '
    return start+(tail if tail else f'{n}:s:acc:st {n}:s:st {n}:s:st '+('r:s' if short else f'{n}:s:st'))
for p,n,n9,n11 in (('v1','Eb4','Gb4','F4'),('v2','Bb3','Cb4','Db4'),('va','Gb3','Eb3','Ab3'),('vc','Eb2','Ab2','Db3')):
    for m in (7,8):put(p,m,rhythm7(n))
    put(p,9,rhythm7(n9));put(p,10,rhythm7(n9,short=True));put(p,11,rhythm7(n11));dynamics(p,7,'mf')
put('v1',8,rhythm7('Eb4','Eb4:s:acc:ss F4:s Gb4:s Ab4:s:se'))
put('v2',8,rhythm7('Bb3','Cb4:s:acc:ss Db4:s Eb4:s F4:s:se'))
put('v1',11,rhythm7('F4','F4:s:acc:ss Gb4:s Ab4:s Bb4:s:se'))
put('v2',11,rhythm7('Db4','Db4:s:acc:ss Eb4:s F4:s Ab4:s:se'))
put('v1',12,'D5:e:acc:st:ss Cb5:e:st r:e Ab4:e:acc:st Ab4:e.:ten Bb4:s:ten:ts Bb4:e:ten:te Cb5:e:ten:se')
put('v2',12,'F4:e:acc:st F4:e:st r:e D4:e:acc:st F4:e.:ten:ss Gb4:s:ten:ts Gb4:e:ten:te Ab4:e:ten:se')
put('va',12,'Cb4:e:st Ab3:e:st r:e Cb4:e:acc:st Cb4:h')
put('vc',12,'Cb3:e:acc:st Cb3:e:st r:e Cb3:e:acc:st Cb3:h')
# ---- 结束：02_extend_12.py ----

# ---- 原录入段：02_extend_19.py ----
"""PDF32 lower system, measures 13–19."""
TIME_CHANGES.update({13:(5,4),14:(4,4)});TEMPOS.update({14:107,19:104});SYSTEMS.add(13)
words('pic',13,'rit.');words('v1',13,'rit.')
for p,n,n14 in [('tr1','C5','E5'),('tr23','C4+F4','C4+G4'),('tb','Bb2+Eb3','D3+F3'),('bt','Bb1','Bb1'),('tu','Bb1','Bb1')]:
    put(p,13,f'{n}:w:ten:ts {n}:q:te');put(p,14,f'{n14}:w:ten')
    dynamics(p,13,'sf');wedge(p,13,'crescendo');wedge(p,13,'stop',20);dynamics(p,13,'f',20)
    dynamics(p,14,'sfp');wedge(p,14,'crescendo');wedge(p,14,'stop',16)
for p,o in [('tr1',5),('tr23',4)]:
    put(p,15,f'F{o}:q:ten G{o}:e:ten Ab{o}:e:ten F{o}:h:ten:ts');put(p,16,f'F{o}:w:ten:te')
    put(p,17,f'E{o}:q:ten F{o}:e:ten G{o}:e:ten E{o}:h:ten:ts')
    put(p,18,f'E{o}:w:ten:te:ts');put(p,19,f'E{o}:w:ten:te')
    dynamics(p,15,'f');dynamics(p,17,'sf');words(p,15,'vibrato',8);words(p,17,'vibrato',8)
    wedge(p,18,'diminuendo');wedge(p,19,'stop',16)
words('tr23',15,'a2')
for p,n15,n17 in [('tb','Gb3+Bb3','D3+Bb3'),('bt','Bb2','Bb2'),('tu','Eb2','Bb1')]:
    put(p,15,f'{n15}:w:ts');put(p,16,f'{n15}:w:te');put(p,17,f'{n17}:w:ts');put(p,18,f'{n17}:w:te:ts');put(p,19,f'{n17}:w:te')
    for m in (15,17):dynamics(p,m,'sf');wedge(p,m,'crescendo');wedge(p,m,'stop',16)
    for m,end in [(16,16),(18,19)]:wedge(p,m,'diminuendo');wedge(p,end,'stop',16)
for p in ('hn12','hn34'):
    for m in (16,18):
        es=seq('r:q F4:q:acc F5:h:acc');es[1]['gliss_start']=True;es[2]['gliss_stop']=True;put(p,m,es);dynamics(p,m,'f',4);words(p,m,'a2',4)
put('ti',13,'Bb2:w:tr:ts Bb2:q:tr:te');put('ti',14,'Bb2:w:tr');put('ti',15,'Eb3:q r:q r:h')
for m in (13,14):dynamics('ti',m,'mp');wedge('ti',m,'crescendo');wedge('ti',m,'stop',20 if m==13 else 16)
dynamics('ti',13,'f',20);dynamics('ti',15,'f');put('tam',15,'u:w:ls');dynamics('tam',15,'f')
for m,scale,top in [(16,'Eb3 F3 Gb3 A#3 Bb3 C4 D4','Eb6'),(18,'D3 Eb3 F3 Gb3 A#3 Bb3 Cb4','D6')]:
    es=seq(' '.join(n+':t' for n in scale.split()));es[-1]['gliss_start']=True;es.append({'forward':True,'dur':Fraction(25,2)})
    put('hp',m,es,2);es=seq(f'r:h {top}:h');es[-1]['gliss_stop']=True;put('hp',m,es);dynamics('hp',m,'f',0,2);words('hp',m,'gliss. ↓',12)
for p in ('pf','gt'):
    put(p,13,' '.join(['slash:q']*5));put(p,14,' '.join(['slash:q']*4))
    for m in (15,17):put(p,m,'slash:w:ts')
    for m in (16,19):put(p,m,'slash:w:te')
    put(p,18,'slash:w:te:ts')
    for m,c in ((13,'Bb7sus4'),(14,'Bb7b9'),(15,'Ebm'),(17,'Bb7')):direction(p,m,'harmony',c)
for m in range(13,20):put('pf',m,[{'forward':True,'dur':Fraction(20 if m==13 else 16)}],2)
for p,n13,nq,n14,n15,n17 in [('v1','Bb4','Eb5','Bb5','Eb5','D4'),('v2','Eb4','F4','D5','Gb4','Bb3'),('va','Ab3','Ab3','F4','Bb3','F3')]:
    es=seq(f'{n13}:w:ten {nq}:q:ss');es[-1]['gliss_start']=True;put(p,13,es)
    es=seq(f'{n14}:w:ten:se');es[0]['gliss_stop']=True;put(p,14,es)
    for m in (13,):dynamics(p,m,'sf');wedge(p,m,'crescendo');wedge(p,14,'stop',16)
    for m,n,flags in [(15,n15,'ts'),(16,n15,'te'),(17,n17,'ts'),(18,n17,'te:ts'),(19,n17,'te')]:put(p,m,f'{n}:w:tr:{flags}')
put('vc',13,'Bb2:h.:ss F3:q:se Bb2:q:ss');data['vc'][13][1][-1]['gliss_start']=True
put('vc',14,'Bb3:w:ten:se');data['vc'][14][1][0]['gliss_stop']=True
put('cb',13,'Bb2:w:ts Bb2:q:te');put('cb',14,'Bb2:w');words('cb',13,'arco');dynamics('cb',14,'sfp')
for p,n15,n17 in [('vc','Eb2','Bb2'),('cb','Eb3','Bb2')]:
    dynamics(p,13,'sf');wedge(p,13,'crescendo');wedge(p,14,'stop',16)
    for m,n,flags in [(15,n15,'ts'),(16,n15,'te'),(17,n17,'ts'),(18,n17,'te:ts'),(19,n17,'te')]:put(p,m,f'{n}:w:tr:{flags}')
for p in ('v1','v2','va','vc','cb'):
    for m in (15,17):dynamics(p,m,'sf');wedge(p,m,'crescendo');wedge(p,m,'stop',16)
    wedge(p,16,'diminuendo');wedge(p,16,'stop',16);wedge(p,18,'diminuendo');wedge(p,19,'stop',16)
# ---- 结束：02_extend_19.py ----

# ---- 原录入段：02_extend_30.py ----
"""PDF33: measures 20–30, manually read."""
SYSTEMS.update({20,26});REHEARSALS[20]='B';TEMPOS.update({20:100,21:106})
for p,o in [('fl',6),('ob',5),('v1',5)]:
    put(p,20,f'Eb{o}:q:ten F{o}:e:ten Gb{o}:e:ten Eb{o}:h:ten');dynamics(p,20,'ff' if p=='v1' else 'f');wedge(p,20,'diminuendo');wedge(p,20,'stop',16)
for p,n in [('tr1','C5'),('tr23','F4+Ab4'),('tb','Gb3+Bb3'),('bt','Bb2'),('tu','Eb2')]:
    put(p,20,n+':w:acc');dynamics(p,20,'f');wedge(p,20,'diminuendo');wedge(p,20,'stop',16)
put('tam',20,'u:w:ls');dynamics('tam',20,'f')
put('fl',23,'r:h r:q Eb5:s:ss F5:s Gb5:s Ab5:s');put('fl',24,'Bb5:q. Eb6:e:ts Eb6:h:te:se');dynamics('fl',23,'mf',12);wedge('fl',24,'diminuendo',8);wedge('fl',24,'stop',16)
put('cl',23,'r:h r:q F4:s:ss G4:s Ab4:s Bb4:s');put('cl',24,'C5:q. F5:e:ts F5:h:te:se');dynamics('cl',23,'mf',12)
put('ob',24,'r:h r:e Bb3:e:ss Gb4:e F4:e');put('ob',25,'F4:q. Ab4:e:ts Ab4:h:te:ts');put('ob',26,'Ab4:h:te:se Ab4:e.:ten Bb4:s:ten:ts Bb4:e:ten:te Cb5:e:ten');put('ob',27,'Bb4:w');dynamics('ob',24,'mf',10);wedge('ob',27,'crescendo');wedge('ob',27,'stop',16)
put('bs',25,'r:h r:e C4:e:ss Bb3:e Ab3:e');put('bs',26,'F3:h:se Ab3:e.:ten Bb3:s:ten:ts Bb3:e:ten:te Cb4:e:ten');put('bs',27,'Bb3:w');dynamics('bs',25,'mf',10);wedge('bs',27,'crescendo');wedge('bs',27,'stop',16)
put('fl',27,'r:h r:q r:e D6:s:ss Eb6:s');put('fl',28,'F6:w:se')
put('cl',27,'r:h r:q r:e E5:s:ss F5:s');put('cl',28,'G5:w:se')
for p,n29,n30 in [('pic','D6','D6'),('fl','Ab6','Bb6'),('ob','F5+Ab5','G5+Bb5'),('cl','C5+E5','C5+E5'),('bs','Bb2+Bb3','Bb1+Bb2')]:
    put(p,29,n29+':w');put(p,30,n30+':w');wedge(p,29,'crescendo');wedge(p,30,'stop',16)
dynamics('pic',29,'mf');dynamics('pic',30,'f',16)
for p in ('pf','gt'):
    for m in range(20,31):put(p,m,'slash:q slash:q slash:q slash:q')
    for m,c in [(20,'Ebm'),(23,'Abm7'),(25,'Db'),(26,'Bdim7'),(27,'Bb7sus4'),(29,'Bb7')]:direction(p,m,'harmony',c)
for m in range(20,31):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('v2',20,'Eb4:q:ten F4:e:ten Gb4:e:ten Eb4:h:ten');dynamics('v2',20,'ff');wedge('v2',20,'diminuendo');wedge('v2',20,'stop',16)
for p,n in [('va','Gb3+Bb3'),('vc','Eb2'),('cb','Eb3')]:put(p,20,n+':w:tr:acc');dynamics(p,20,'f');wedge(p,20,'diminuendo');wedge(p,20,'stop',16)
words('va',20,'div.');words('va',21,'unis.')
put('v1',21,'Eb4:q. Bb4:e:ts Bb4:h:te:ts');put('v1',22,'Bb4:h.:te:ts Bb4:e:te Ab4:s:ss Bb4:s:se')
put('v2',21,'Bb3:q. Gb4:e:ts Gb4:h:te:ts');put('v2',22,'Gb4:h.:te:ts Gb4:e:te Eb4:s:ss F4:s:se')
put('v1',23,'Cb5:q. Ab4:e:ts Ab4:h:te:ts');put('v1',24,'Ab4:h:te:ts Ab4:e:te Bb3:e:ss Gb4:e F4:e:se')
put('v2',23,'Gb4:q. Eb4:e:ts Eb4:h:te:ts');put('v2',24,'Eb4:h:te:ts Eb4:e:te Bb3:e:ss Gb4:e F4:e:se')
put('v1',25,'F4:q. Ab4:e:ts Ab4:h:te:ts');put('v1',26,'Ab4:h:te Ab4:e.:ten Bb4:s:ten:ts Bb4:e:te:ten Cb5:e:ten')
put('v2',25,'Db4:q. F4:e:ts F4:h:te:ts');put('v2',26,'F4:h:te F4:e.:ten Gb4:s:ten:ts Gb4:e:te:ten Ab4:e:ten')
put('v1',27,'Bb4:h.:ts Bb4:e:te D5:s:ss Eb5:s');put('v1',28,'F5:w:se');put('v1',29,'Ab5:w');put('v1',30,'Bb5:w:tr')
put('v2',27,'Eb4:h.:ts Eb4:e:te C5:s:ss Ab4:s');put('v2',28,'Bb4:w:se');put('v2',29,'D5:w');put('v2',30,'D5:w:tr')
put('va',21,'Gb3:w');put('va',22,'Gb3:q:ss Ab3:q Bb3:h:se');put('va',23,'Ab3:w:ts');put('va',24,'Ab3:h:te:ts Ab3:e:te Gb3:e:ss Bb3:e Cb4:e:se');put('va',25,'Ab3:w');put('va',26,'D4:w');put('va',27,'F3:h:ss Ab3:h:se');put('va',28,'Eb4:w');put('va',29,'F4:w');put('va',30,'F4:w:tr')
put('vc',21,'Eb2:w');put('vc',22,'Eb2:q:ss Bb2:q Eb3:h:se');put('vc',23,'Ab2:h.:ss Eb3:q:se');put('vc',24,'Ab3:e:ss Gb3:e F3:e Eb3:e:ts Eb3:e:te Ab2:q.:se');put('vc',25,'Db2:w');put('vc',26,'Cb3:e:ss F2:e Cb3:h.:se');put('vc',27,'Bb2:e:ss F2:e Cb3:e Bb2:e:ts Bb2:h:te:se')
for m,n in [(21,'Eb3'),(22,'Eb3'),(23,'Ab2'),(24,'Ab3'),(25,'Db3'),(26,'Cb3'),(27,'Bb2')]:put('cb',m,n+':w')
for p in ('vc','cb'):
    put(p,28,'Bb2:q F3:e Bb3:e:ts Bb3:h:te:ts');put(p,29,'Bb3:h:te Bb2:h');put(p,30,'Bb2:w:tr')
for p in ('v1','v2'):dynamics(p,21,'f');dynamics(p,27,'sf');wedge(p,27,'crescendo');wedge(p,27,'stop',14)
for p in ('va','vc','cb'):dynamics(p,21,'mf')
for p in ('v1','v2','va','vc','cb'):wedge(p,29,'crescendo');wedge(p,30,'stop',16)
# ---- 结束：02_extend_30.py ----

# ---- 原录入段：02_extend_36.py ----
"""PDF34: measures 31–36."""
SYSTEMS.add(31);REHEARSALS[35]='C';TEMPOS.update({34:93,35:99,36:108});direction('pic',34,'tempo',87,4)
for p,o in [('fl',6),('ob',5),('v1',5),('v2',4)]:
    put(p,31,f'Eb{o}:q:ten F{o}:e:ten Gb{o}:e:ten Eb{o}:h:ten:ts');put(p,32,f'Eb{o}:w:ten:te:ts');put(p,33,f'Eb{o}:w:ten:te')
    put(p,34,f'D{o}:q:ten Eb{o}:e:ten F{o}:e:ten D{o}:h:ten');put(p,35,f'Eb{o}:w:acc')
for m,s in [(31,'F4+F5:q:ten G4+G5:e:ten Ab4+Ab5:e:ten F4+F5:h:ten:ts'),(32,'F4+F5:w:ten:te:ts'),(33,'F4+F5:w:ten:te'),(34,'E4+E5:q:ten F4+F5:e:ten G4+G5:e:ten E4+E5:h:ten'),(35,'F4+F5:w:acc')]:put('cl',m,s)
put('pic',34,'D6:q:ten Eb6:e:ten F6:e:ten D6:h:ten');direction('pic',34,'tempo',87,4);put('pic',35,'Eb6:w:acc');dynamics('pic',34,'f')
for p,n in [('bs','Eb2+Bb2'),('tr1','C5'),('tr23','Ab4'),('tb','Gb3+Bb3'),('bt','Bb2'),('tu','Eb2'),('va','Bb3'),('vc','Eb2'),('cb','Eb3'),('ti','Eb3')]:
    trem=':tr' if p in ('va','vc','cb','ti') else ''
    for m,flags in [(31,'acc:ts'),(32,'te:ts'),(33,'te')]:put(p,m,f'{n}:w{trem}:{flags}')
for p in ('hn12','hn34'):
    put(p,32,'Bb4+Db5:q:ss C5+Eb5:e Db5+F5:e Bb4+Db5:h:ts');put(p,33,'Bb4+Db5:w:te:se');dynamics(p,32,'f')
for p,n in [('bs','Bb1+Bb2'),('tb','D3+Bb3'),('bt','Bb2'),('tu','Bb1'),('va','F3'),('vc','Bb2'),('cb','Bb2'),('ti','Bb2')]:put(p,34,n+':w'+(':tr' if p in ('va','vc','cb','ti') else ''))
for p,o in [('tr1',5),('tr23',4)]:
    put(p,34,f'E{o}:q F{o}:e G{o}:e E{o}:h');words(p,34,'espressivo');words(p,34,'vibrato',8)
for p,n in [('bs','Eb2+Eb3'),('tr1','F5'),('tr23','Ab4'),('tb','Eb3+Bb3'),('bt','Bb2'),('tu','Eb2'),('va','Gb3+Bb3'),('vc','Eb2'),('cb','Eb3')]:put(p,35,n+':w:acc')
put('ti',35,'Eb3:w:tr:ts');put('ti',36,'Eb3:w:tr:te');words('va',35,'div.');words('tr23',31,'1.');words('ob',31,'a2')
for p in ('fl','ob','cl','bs','tr1','tr23','tb','bt','tu','ti','v1','v2','va','vc','cb'):
    dynamics(p,31,'ff' if p in ('v1','v2') else 'f');wedge(p,32 if p not in ('v1','v2','va','vc','cb') else 31,'diminuendo');wedge(p,33,'stop',16)
    dynamics(p,34,'ff' if p in ('tr1','tr23','tb','v1','v2') else 'f');wedge(p,34,'diminuendo');wedge(p,34,'stop',16)
for p in ('pic','fl','ob','cl','bs','tr1','tr23','tb','bt','tu','ti','v1','v2','va','vc','cb'):dynamics(p,35,'mf');wedge(p,35,'diminuendo');wedge(p,35,'stop',16)
for m in (31,34,35):
    put('bd',m,'u:h:ls r:q r:q' if m==34 else 'u:q:ls r:q r:h');put('cy',m,'u:w:ls')
    if m!=35:put('tam',m,'u:w:ls')
for p in ('bd','cy','tam'):dynamics(p,31,'f')
for m,src in [(32,16),(34,18)]:
    for st in (1,2):put('hp',m,data['hp'][src][st],st)
for p in ('pf','gt'):
    for m,flags in [(31,'ts'),(32,'te:ts'),(33,'te'),(34,''),(35,'ts' if p=='gt' else ''),(36,'te')]:put(p,m,'slash:w'+(':'+flags if flags else ''))
    for m,c in [(31,'Ebm7'),(34,'Bb7'),(35,'Ebm')]:direction(p,m,'harmony',c)
for m in range(31,37):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
for p in ('pf','v1'):
    put(p,36,join(seq('Bb3:s:acc:ss Cb4:s Eb4:s F4:s:se Gb4:s:ss Bb4:s Cb5:s Eb5:s:se'),tri('F5:e:acc:ss Gb5:e Bb5:e:se'),tri('Cb6:e:acc:ss Eb6:e F6:e:se')));dynamics(p,36,'ff')
put('fl',36,join(seq('r:h'),tri('F5:e:acc:ss Gb5:e Bb5:e:se'),tri('Cb6:e:acc:ss Eb6:e F6:e:se')))
for p in ('ob','v2'):put(p,36,join(seq('r:h'),tri('F4:e:acc:ss Gb4:e Bb4:e:se'),tri('Cb5:e:acc:ss Eb5:e F5:e:se')))
put('cl',36,join(seq('r:q Ab3:s:ss C4:s Db4:s F4:s:se'),tri('G4:e:acc:ss Ab4:e C5:e:se'),tri('Db5:e:acc:ss F5:e G5:e:se')));words('cl',36,'a2',4)
put('va',36,join(seq('r:q Gb3:s:ss Bb3:s Cb4:s Eb4:s:se'),tri('F4:e:acc:ss Gb4:e Bb4:e:se'),tri('Cb5:e:acc:ss Eb5:e F5:e:se')))
for p in ('bs','vc'):put(p,36,'Bb2:s:acc:ss Cb3:s Eb3:s F3:s:se Gb3:s:ss Bb3:s Cb4:s Eb4:s:se r:h')
putv('bs',36,2,'Eb2:w')
for p,n in [('hn12','F4+Bb4'),('hn34','Bb3+Db4'),('tr1','C5'),('tr23','Ab4'),('tb','Eb3+Bb3'),('bt','Eb2'),('tu','Eb2'),('cb','Eb3')]:put(p,36,n+':w');dynamics(p,36,'sf');wedge(p,36,'crescendo');wedge(p,36,'stop',16)
for p,off in [('fl',8),('ob',8),('cl',4),('bs',0),('v2',8),('va',4),('vc',0)]:dynamics(p,36,'ff',off)
wedge('ti',36,'crescendo');wedge('ti',36,'stop',16)
# ---- 结束：02_extend_36.py ----

# ---- 原录入段：02_extend_42.py ----
"""PDF35: measures 37–42."""
SYSTEMS.add(37);REHEARSALS[37]='D';TEMPOS[37]=127
for p,patterns in [('cl',['C5 Bb4 Ab4 G4','Bb4 C5 Db5 F5','Db5 Bb4 G4 F4']),('bs',['Bb3 Ab3 Gb3 F3','Ab3 Bb3 Cb4 Eb4','Cb4 Ab3 F3 Eb3']),('va',['Bb4 Ab4 Gb4 F4','Ab4 Bb4 Cb5 Eb5','Cb5 Ab4 F4 Eb4'])]:
    for m,i in [(37,0),(38,0),(39,1),(40,1),(41,2)]:put(p,m,' '.join(n+':q:ten' for n in patterns[i].split()))
    dynamics(p,37,'f')
words('bs',37,'a2')
put('cl',42,'Db5:q:ten Bb4:q:ten G4+Bb4:e.:ten Ab4+C5:s:ten:ts Ab4+C5:e:te:ten Bb4+Db5:e:ten')
put('bs',42,'Cb4:q:ten Ab3:q:ten F3:e.:ten Gb3:s:ten:ts Gb3:e:te:ten Ab3:e:ten')
put('va',42,'Cb5:q:ten Ab4:q:ten F4:e.:ten Gb4:s:ten:ts Gb4:e:te:ten Ab4:e:ten')
for p,ns in [('fl',('Ab5','Bb5','Cb6')),('ob',('Ab4+Cb5','Bb4+Db5','Cb5+Eb5')),('tr1',('Bb4','C5','Db5')),('tr23',('Bb4','C5','Db5'))]:
    a,b,c=ns;put(p,42,f'r:h {a}:e.:ten {b}:s:ten:ts {b}:e:te:ten {c}:e:ten');dynamics(p,42,'mf',8)
for p in ('cl','bs'):dynamics(p,42,'mf',8)
put('ti',37,'Eb3:q r:q r:h');dynamics('ti',37,'f')
for p in ('pf','gt'):
    for m in range(37,43):put(p,m,'slash:q slash:q slash:q slash:q')
    for m,c in [(37,'Ebm'),(39,'Abm'),(41,'Fdim')]:direction(p,m,'harmony',c)
words('pf',37,'Backing')
for m in range(37,43):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
for p,n1,n2,n3 in [('v1','Eb6','Cb6','Ab5'),('v2','Gb5','Ab5','D5')]:
    for m,n,t in [(37,n1,'ts'),(38,n1,'te'),(39,n2,'ts'),(40,n2,'te'),(41,n3,'ts')]:put(p,m,f'{n}:w:{t}')
    dynamics(p,37,'mf')
put('v1',42,'Ab5:h:te Ab5:e.:ten Bb5:s:ten:ts Bb5:e:te:ten Cb6:e:ten')
put('v2',42,'D5:h:te Ab4:e.:ten Bb4:s:ten:ts Bb4:e:te:ten Cb5:e:ten')
put('vc',37,'Eb3:w:ts');put('vc',38,'Eb3:h:te Bb2:h');put('vc',39,'Ab2:h:ss Eb3:h:se');put('vc',40,'Ab3:w');put('vc',41,'F2:q:ss C3:q F3:q C3:q:se');put('vc',42,'F3:w');dynamics('vc',37,'mf')
for m,n in [(37,'Eb3'),(38,'Eb3'),(39,'Ab2'),(40,'Ab2'),(41,'F2'),(42,'F2')]:put('cb',m,' '.join([n+':q:ten:st']*4))
dynamics('cb',37,'mf')
# ---- 结束：02_extend_42.py ----

# ---- 原录入段：02_extend_47.py ----
"""PDF36: measures 43–47, first vocal entries."""
SYSTEMS.add(43)
for p,a,b,tail in [('fl','D6','F6','D6:e:acc:ss Ab5:e F5:e:se'),('ob','Bb4+D5','D5+F5','D5:e:acc:ss Ab4:e F4:e:se'),('cl','C5+E5','E5+G5','E5:e:acc:ss Bb4:e G4:e:se'),('v1','D6','F6','D6:e:acc:ss Ab5:e F5:e:se'),('v2','D5','F5','D5:e:acc:ss Ab4:e F4:e:se'),('va','Bb4','Ab4','Cb5:e:acc:ss F4:e D4:e:se')]:
    put(p,43,f'{a}:q.:ten {b}:e:ten:ts {b}:h:ten:te:ts');put(p,44,join(seq(f'{b}:h.:ten:te'),tri(tail)))
    wedge(p,43,'crescendo');wedge(p,43,'stop',16);dynamics(p,44,'f');wedge(p,44,'crescendo');wedge(p,44,'stop',12)
put('bs',43,'Bb3:w');put('bs',44,'Bb1+Bb2:w');wedge('bs',43,'crescendo');wedge('bs',44,'stop',16)
for p in ('hn12','hn34'):
    put(p,43,'r:q C4+C5:q Db4+Db5:e. Eb4+Eb5:s:ts Eb4+Eb5:e:te C4+C5:e');put(p,44,'F4+F5:w');dynamics(p,43,'f',4);wedge(p,44,'crescendo');wedge(p,44,'stop',16)
for p in ('tr1','tr23'):
    put(p,43,'E5:q.:ten G5:e:ten:ts G5:h:ten:te:ts');put(p,44,'G5:h.:ten:te r:q');wedge(p,43,'crescendo');wedge(p,44,'stop',12);dynamics(p,44,'f',12)
for p,n in [('tb','Bb3+D4'),('bt','F3'),('tu','Bb1'),('ti','Bb2')]:
    trem=':tr' if p=='ti' else ''
    put(p,43,f'{n}:w{trem}:ts');put(p,44,f'{n}:w{trem}:te');dynamics(p,43,'p');wedge(p,43,'crescendo');wedge(p,44,'stop',16)
    if p!='ti':dynamics(p,44,'f',16)
put('ti',45,'Eb3:q r:q r:h');dynamics('ti',45,'f')
es=seq('Bb2:t Cb3:t D3:t Eb3:t F3:t Gb3:t Ab3:t');es[-1]['gliss_start']=True;es.append({'forward':True,'dur':Fraction(25,2)});put('hp',44,es,2);put('hp',44,[{'forward':True,'dur':Fraction(16)}]);dynamics('hp',44,'f',0,2)
es=seq('Eb6:q r:q r:h');es[0]['gliss_stop']=True;put('hp',45,es)
for p in ('pf','gt'):
    for m in range(43,48):put(p,m,'slash:q slash:q slash:q slash:q')
    for m,c in [(43,'Bb7'),(45,'Ebm'),(47,'Abm')]:direction(p,m,'harmony',c)
for m in range(43,48):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('vo1',44,'r:q Bb3:q Gb4:q F4:q');lyrics('vo1',44,['い','つ','か'])
put('vo1',45,'Eb4:q. Bb4:e:ts Bb4:h:te:ts');lyrics('vo1',45,['き','っと','ー'])
put('vo1',46,'Bb4:h:te r:q r:e Ab4:s Bb4:s');lyrics('vo1',46,['ー','い','ち'])
put('vo1',47,'Ab4:q. Cb5:e:ts Cb5:h:te:ts');lyrics('vo1',47,['ばん','ぼし','ー'])
put('vo2',45,'r:h r:q Gb4:e F4:e');lyrics('vo2',45,['よ','り'])
put('vo2',46,'Gb4:q. Eb4:e:ts Eb4:q:te r:q');lyrics('vo2',46,['そ','って','ー'])
put('vo2',47,'r:h r:e Gb4:e Gb4:e F4:e');lyrics('vo2',47,['い','ち','ば'])
put('v1',46,'Bb5:w:tr');put('v2',46,'Eb5:w:tr')
for p in ('v1','v2'):dynamics(p,46,'sf');wedge(p,46,'crescendo');wedge(p,46,'stop',16)
put('vc',43,'Bb2:q.:ss F3:e:ts F3:e:te C4:e:se Bb3:q:ss:ts');put('vc',44,'Bb3:e:te Ab3:e Gb3:e F3:e Bb2:h:se');wedge('vc',43,'crescendo');wedge('vc',44,'stop',16)
for m in (43,44):put('cb',m,'Bb2:q:ten:st Bb2:q:ten:st Bb2:q:ten:st Bb2:q:ten:st')
wedge('cb',43,'crescendo');wedge('cb',44,'stop',16)
for m,notes in [(45,'Gb3 Ab3 Bb3 Gb3 Ab3 Bb3 Gb3 Ab3'),(46,'Gb3 Ab3 Bb3 Gb3 Ab3 Bb3 Gb3 Ab3'),(47,'Cb4 Db4 Eb4 Cb4 Db4 Eb4 Cb4 Db4')]:put('va',m,' '.join(n+':e:st' for n in notes.split()))
for m,n,nb in [(45,'Eb2','Eb3'),(46,'Eb2','Eb3'),(47,'Ab2','Ab2')]:
    put('vc',m,' '.join([n+':e:st']*8));put('cb',m,' '.join([nb+':e:st']*8))
for p in ('va','vc','cb'):dynamics(p,45,'f')
# ---- 结束：02_extend_47.py ----

# ---- 原录入段：02_extend_58.py ----
"""PDF37: measures 48–58."""
SYSTEMS.update({48,53})
for p in ('pf','gt'):
    for m in range(48,59):put(p,m,'slash:q slash:q slash:q slash:q')
    for m,c in [(48,'Abm'),(49,'Fdim'),(51,'Bb7'),(53,'Ebm'),(55,'Abm'),(57,'Fdim')]:direction(p,m,'harmony',c)
for m in range(48,59):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
for p,n48,n50 in [('v1','Gb5','Ab5'),('v2','Eb5','Cb5')]:
    for m,n in [(48,n48),(50,n50)]:put(p,m,n+':w:tr');dynamics(p,m,'sf');wedge(p,m,'crescendo');wedge(p,m,'stop',16)
for p,o in [('fl',5),('v1',5),('v2',4)]:
    put(p,51,f'r:h r:q D{o}:e:ss Eb{o}:e:se');put(p,52,f'F{o}:e:ss Gb{o}:q:se Ab{o}:e:ts Ab{o}:h:te');dynamics(p,51,'mf',12);wedge(p,51,'crescendo',12);wedge(p,52,'stop',16)
for p,hi,lo in [('fl','Bb5','F5'),('v1','Bb5','F5'),('v2','Bb4','F4')]:
    o=hi[-1];put(p,53,f'Bb{o}:w:ts');put(p,54,f'Bb{o}:h:te:ts Bb{o}:e:te Ab{o}:s:ss Gb{o}:s:se F{o}:s:ss Gb{o}:s Ab{o}:e:se');put(p,55,f'Gb{o}:w');put(p,56,f'Eb{o}:w');put(p,57,f'F{o}:h:ts F{o}:e:te D{o}:s:ss Eb{o}:s:se F{o}:s:ss Eb{o}:s D{o}:s Eb{o}:s:se');put(p,58,f'F{o}:w');dynamics(p,53,'f')
for p in ('hn12','hn34'):
    put(p,56,join(tri('G4:q Ab4:q Bb4:q'),tri('Bb4:q C5:q Db5:q')));put(p,57,'Eb5:w:acc');dynamics(p,56,'f');words(p,56,'a2')
for p,n53,n55,n57 in [('tr1','C5','Db5','Bb4'),('tr23','F4+Ab4','F4+Bb4','E4+G4'),('tb','Eb3+Bb3','Ab3+Eb4','F3+Cb4'),('bt','Eb2','Ab2','F2'),('tu','Eb2','Ab2','F2')]:
    for m,n in [(53,n53),(55,n55)]:put(p,m,f'{n}:h.:acc:ts {n}:e:te {n}:s:st {n}:s:st');dynamics(p,m,'mf');wedge(p,m,'crescendo');wedge(p,m,'stop',12)
    for m,n in [(54,n53),(56,n55)]:put(p,m,f'{n}:e:st r:e r:q r:e {n}:q.:ten')
    put(p,57,f'{n57}:w:acc')
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu','ti'):wedge(p,57,'crescendo');wedge(p,57,'stop',10);wedge(p,57,'diminuendo',10);wedge(p,57,'stop',16)
for m in (53,55):put('ti',m,'Eb3:h.:tr r:e Eb3:s Eb3:s')
for m in (54,56):put('ti',m,'Eb3:q r:q r:h')
put('ti',57,'Eb3:w:tr:acc');dynamics('ti',53,'mf');wedge('ti',57,'crescendo');wedge('ti',57,'stop',10);wedge('ti',57,'diminuendo',10);wedge('ti',57,'stop',16)
def s2_vocal(p,m,notes,syllables):put(p,m,notes);lyrics(p,m,syllables)
s2_vocal('vo1',48,'Cb5:h:te r:q Ab4:e Gb4:e',['ー','み','よ'])
s2_vocal('vo1',49,'F4:q. Ab4:e:ts Ab4:h:te:ts',['う','と','ー'])
s2_vocal('vo1',50,'Ab4:h:te Ab4:e. Bb4:s:ts Bb4:e:te Cb5:e',['ー','い','った','ー','の'])
s2_vocal('vo1',51,'Bb4:w:ts',['に']);s2_vocal('vo1',52,'Bb4:q:te r:q r:h',['ー'])
s2_vocal('vo2',48,'Gb4:q Gb4:e Eb4:e:ts Eb4:q:te r:q',['ん','ほ','し','ー'])
s2_vocal('vo2',49,'Cb4:q. F4:e:ts F4:h:te:ts',['う','と','ー'])
s2_vocal('vo2',50,'F4:h:te Cb4:e. Db4:s:ts Db4:e:te D4:e',['ー','い','った','ー','の'])
s2_vocal('vo2',51,'F4:w:ts',['に']);s2_vocal('vo2',52,'F4:q:te Bb3:q Gb4:q F4:q',['ー','ふ','た','り'])
s2_vocal('vo1',53,'r:h r:q Gb4:e F4:e',['こ','の'])
s2_vocal('vo1',54,'Gb4:q. Eb4:e:ts Eb4:q:te r:e Ab4:s Bb4:s',['み','ち','ー','わ','か'])
s2_vocal('vo1',55,'Cb5:q. Cb5:e:ts Cb5:h:te:ts',['つ','に','ー'])
s2_vocal('vo1',56,'Cb5:h:te r:q Cb5:e Bb4:e',['ー','じゅ','う'])
s2_vocal('vo1',57,'Ab4:w:ts',['ぶん']);s2_vocal('vo1',58,'Ab4:q:te Ab4:q F4:q Ab4:q',['ー','じ','か','ん'])
s2_vocal('vo2',53,'Eb4:q Bb3:e Bb3:e:ts Bb3:h:te:ts',['に','ー','は','ー'])
s2_vocal('vo2',54,'Bb3:h:te r:q r:e F4:s Gb4:s',['ー','わ','か'])
s2_vocal('vo2',55,'Ab4:q Eb4:e Eb4:e:ts Eb4:h:te:ts',['つ','ー','に','ー'])
s2_vocal('vo2',56,'Eb4:h:te r:h',['ー'])
s2_vocal('vo2',57,'r:q r:e F4:e:ts F4:e:te Eb4:q D4:e',['じゅう','ー','ぶ','ん'])
s2_vocal('vo2',58,'Cb4:h. r:q',['な'])
for m,notes in [(48,'Cb4 Db4 Eb4 Cb4 Db4 Eb4 Cb4 Db4'),(49,'Ab3 Bb3 Cb4 Ab3 Bb3 Cb4 Ab3 Cb4'),(50,'Ab3 Bb3 Cb4 Ab3 Bb3 Cb4 Ab3 Cb4'),(51,'D4 Eb4 F4 D4 Eb4 F4 D4 Eb4'),(52,'D4 Eb4 F4 D4 Eb4 F4 D4 Eb4'),(53,'Gb3 Ab3 Bb3 Gb3 Ab3 Bb3 Gb3 Ab3'),(54,'Gb3 Ab3 Bb3 Gb3 Ab3 Bb3 Gb3 Ab3'),(55,'Cb4 Db4 Eb4 Cb4 Db4 Eb4 Cb4 Db4'),(56,'Cb4 Db4 Eb4 Cb4 Db4 Eb4 Cb4 Db4'),(57,'Ab3 Bb3 Cb4 Ab3 Bb3 Cb4 Ab3 Cb4'),(58,'Ab3 Bb3 Cb4 Ab3 Bb3 Cb4 Ab3 Cb4')]:put('va',m,' '.join(n+':e:st' for n in notes.split()))
for m,n,nb in [(48,'Ab2','Ab2'),(49,'F2','F2'),(50,'F2','F2'),(53,'Eb2','Eb3'),(54,'Eb2','Eb3'),(55,'Ab2','Ab2'),(56,'Ab2','Ab2'),(57,'F2','F2'),(58,'F2','F2')]:
    put('vc',m,' '.join([n+':e:st']*8));put('cb',m,' '.join([nb+':e:st']*8))
for p in ('vc','cb'):
    put(p,51,' '.join(n+':e:st' for n in 'Bb2 Bb2 F2 F2 Bb2 Bb2 F2 F2'.split()))
    put(p,52,' '.join(n+':e:st' for n in 'Bb2 Bb2 Ab2 Ab2 F2 F2 Bb2 Bb2'.split()))
# ---- 结束：02_extend_58.py ----

# ---- 原录入段：02_extend_66.py ----
"""PDF38: measures 59–66."""
SYSTEMS.add(59);REHEARSALS[65]='E';TEMPOS[65]=108
def shape59(a,b,c):return f'{a}:q.:ten {b}:e:ten:ts {b}:q:te:ten {c}:q:ten'
for p,ns in [('pic',('Cb6','Bb5','Ab5')),('fl',('Cb6','Bb5','Ab5')),('ob',('Ab5+Cb6','Gb5+Bb5','F5+Ab5')),('cl',('Bb4+Db5','Ab4+C5','G4+Bb4')),('bs',('Bb2+Bb3',)*3),('hn12',('Eb5+Gb5','Db5+F5','C5+Eb5')),('hn34',('Eb5+Gb5','Db5+F5','C5+Eb5')),('tr1',('Db5','C5','Bb4')),('tr23',('Bb4+Db5','Ab4+C5','G4+Bb4')),('tb',('Ab3+Cb4','Gb3+Bb3','F3+Ab3')),('bt',('Bb2',)*3),('tu',('Bb2',)*3),('xy',('Cb5','Bb4','Ab4'))]:put(p,59,shape59(*ns));dynamics(p,59,'f')
for p in ('pic','fl'):put(p,60,'Gb5:e r:e Eb5:e:ss D5:e Bb4:e:se Gb5:q:ss F5:e:se')
put('ob',60,'D5+Gb5:e r:e C5+Eb5:e:ss C5+D5:e F4+Bb4:e:se D5+Gb5:q:ss Bb4+F5:e:se')
for p in ('cl','tr23'):put(p,60,'E4+Ab4:e r:e D4+F4:e:ss D4+E4:e G3+C4:e:se E4+Ab4:q:ss C4+G4:e:se')
for p in ('hn12','hn34'):put(p,60,'A4+Db5:e r:e G4+Bb4:e:ss G4+A4:e C4+F4:e:se A4+Db5:q:ss F4+C5:e:se')
put('tr1',60,'Ab4:e r:e F4:e:ss E4:e C4:e:se Ab4:q:ss G4:e:se')
put('xy',60,'Gb4:e r:e Eb4:e D4:e Bb3:e Gb4:q F4:e');words('xy',59,'Glockenspiel')
for p,n in [('bs','Bb2+Bb3'),('tb','D3+Gb3'),('bt','Bb2'),('tu','Bb2')]:put(p,60,n+':e r:e r:q r:h')
for p,n in [('pic','Eb5'),('fl','Eb5'),('ob','Bb4+Eb5'),('cl','C4+F4'),('bs','Eb2+Eb3'),('hn12','F4+Bb4'),('hn34','F4+Bb4'),('tr1','F4'),('tr23','C4+F4'),('tb','Eb3+Gb3'),('bt','Eb2'),('tu','Eb2')]:
    put(p,61,n+':w:ts');put(p,62,n+':h.:te r:q');dynamics(p,61,'mf')
put('xy',61,'Eb4:w');dynamics('xy',61,'mf');put('ti',61,'Eb3:w:tr:ts');put('ti',62,'Eb3:h.:tr:te r:q');dynamics('ti',61,'mf')
for p,o in [('pic',6),('fl',6),('ob',5),('v1',5)]:put(p,65,f'Eb{o}:q:ten F{o}:e:ten Gb{o}:e:ten Eb{o}:h:ten');put(p,66,f'F{o}:w')
for p,n65,n66 in [('cl','Bb4','E5'),('bs','Eb3','Bb3'),('tb','Gb3+Bb3','F3+Bb3'),('bt','Bb2','Bb2'),('tu','Eb2','Bb1')]:put(p,65,n65+':w');put(p,66,n66+':w')
for p in ('hn12','hn34'):
    put(p,65,'Bb4+Db5:q:ss C5+Eb5:e Db5+F5:e Bb4+Db5:h:se');put(p,66,'A4+C5:q:ss Bb4+Db5:e C5+Eb5:e A4+C5:h:se')
put('tr1',65,'F5:q:ten G5:e:ten Ab5:e:ten F5:h:ten');put('tr1',66,'G5:w');words('tr1',65,'espressivo');words('tr1',66,'vibrato')
put('tr23',65,'F4:q:ten G4:e:ten Ab4:e:ten F4:h:ten');putv('tr23',65,2,'C4:w');put('tr23',66,'C4+G4:w');words('tr23',65,'espressivo')
put('xy',65,'Eb4:q F4:e Gb4:e Eb4:h');put('xy',66,'F4:w');put('ti',65,'Eb3:w:tr');put('ti',66,'Bb2:w:tr')
put('bd',65,'u:q:ls r:q r:h');put('bd',66,'u:w:tr');put('cy',65,'u:w');put('cy',66,'u:w');put('tam',65,'u:w:ls')
for p in ('bd','cy','tam'):dynamics(p,65,'f')
wedge('bd',66,'diminuendo');wedge('bd',66,'stop',16)
for p in ('pf','gt'):
    for m in range(59,67):put(p,m,'slash:q slash:q slash:q slash:q')
    for m,c,off in [(59,'Bb7',0),(61,'Ebm7',0),(62,'Bb7',12),(63,'Ebm7',0),(64,'Bb7',12),(65,'Ebm7',0),(66,'Bb7',0)]:direction(p,m,'harmony',c,off)
for m in range(59,67):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s2_vocal('vo1',59,'Cb5:q. Bb4:e:ts Bb4:q:te Ab4:q',['だ','っ','ー','た'])
s2_vocal('vo1',60,'F4:e r:e Eb4:e D4:e Bb3:e Gb4:q F4:e',['ね','な','が','く','な','が'])
s2_vocal('vo1',61,'Eb4:w:ts',['く']);s2_vocal('vo1',62,'Eb4:h.:te r:q',['ー'])
s2_vocal('vo2',59,'Ab4:q. Gb4:e:ts Gb4:q:te F4:q',['だ','っ','ー','た'])
s2_vocal('vo2',60,'Db4:e r:e Cb4:e Cb4:e Bb3:e D4:q D4:e',['ね','な','が','く','な','が'])
s2_vocal('vo2',61,'Bb3:w:ts',['く']);s2_vocal('vo2',62,'Bb3:h.:te r:q',['ー'])
for p,n in [('v1','Ab5'),('v2','Ab4'),('va','D4'),('vc','Bb2'),('cb','Bb2')]:put(p,59,n+':w')
put('v1',60,'F5:q Eb5:e:ss D5:e:ts D5:h:te:se');put('v2',60,'F4:q Eb4:e:ss D4:e:ts D4:h:te:se');put('va',60,'D4:q C4:e:ss Bb3:e:ts Bb3:h:te:se');put('vc',60,'Bb2:w');put('cb',60,'Bb2:w')
for p,n61,n63,tail in [('v1','Eb5','Bb5','Eb5:s:acc:ss F5:s Gb5:s Ab5:s:se'),('v2','Gb4','Eb5','Gb4:s:acc:ss Ab4:s Bb4:s Cb5:s:se'),('va','Bb3','Gb4','Eb4:s:acc:ss F4:s Gb4:s Ab4:s:se')]:
    put(p,61,n61+':w:tr:acc:ts');put(p,62,seq(n61+':h.:tr:te')+seq(tail));put(p,63,n63+':w:tr:acc:ts');put(p,64,n63+':w:tr:te')
for p,n61,n63 in [('vc','Eb2','Eb2'),('cb','Eb3','Eb3')]:
    put(p,61,n61+':w:acc');put(p,62,f'{n61}:q.:ss Bb2:e:ts Bb2:h:te:se');put(p,63,n63+':w:acc:ts');put(p,64,n63+':w:te')
for p in ('v1','v2','va','vc','cb'):
    dynamics(p,61,'mf');wedge(p,61,'crescendo');wedge(p,62,'stop',12);dynamics(p,63,'f');wedge(p,63,'crescendo');wedge(p,64,'stop',16)
put('v2',65,'Gb4:q:ten Ab4:e:ten Bb4:e:ten Gb4:h:ten');put('v2',66,'F4:w');put('va',65,'Bb3:w');put('va',66,'Bb3:w');put('vc',65,'Eb2:q:ss Bb2:q Eb3:h:se');put('vc',66,'Bb2:w');put('cb',65,'Eb3:w');put('cb',66,'Bb2:w')
for p in ('pic','fl','ob','cl','bs','hn12','hn34','tr1','tr23','tb','bt','tu','ti','xy','v1','v2','va','vc','cb'):
    dynamics(p,65,'mf');wedge(p,65,'crescendo');wedge(p,65,'stop',16);wedge(p,66,'diminuendo');wedge(p,66,'stop',16)
# ---- 结束：02_extend_66.py ----

# ---- 原录入段：02_extend_90.py ----
"""PDF39: sparse accompaniment and swing vocal section, measures 67–90."""
SYSTEMS.update({67,73,79,85});REHEARSALS.update({67:'F',77:'G'});TEMPOS.update({69:103,72:106,77:100})
words('pic',67,'Swing: two eighth notes = triplet quarter + eighth')
for p in ('pf','gt'):
    for m in range(67,91):put(p,m,'slash:q slash:q slash:q slash:q')
    put(p,67,'r:q slash:q slash:q slash:q');put(p,68,'slash:q slash:q r:e slash:q.');put(p,84,'slash:h:ts slash:e:te slash:q.')
    for m,c,off in [(67,'Ebm9',4),(68,'Bdim7',0),(68,'Bb7',10),(69,'Ebm9',0),(77,'Ebm9',0),(78,'Abm6',0),(79,'Ab6add9',0),(80,'Gbmaj9',0),(81,'Cbmaj7',0),(82,'Fdim7',0),(83,'Bb7',0),(84,'Ebm9',0),(84,'Bb7b9',10),(85,'Ebm9',0),(86,'Abm6',0),(87,'Db7',0),(88,'Gbmaj9',0),(89,'Cbmaj7',0),(90,'Fdim7',0)]:direction(p,m,'harmony',c,off)
for m in range(67,91):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
for p,n in [('bs','Eb2+Eb3'),('tb','F3+Gb3'),('bt','Eb2')]:
    for m in range(73,77):put(p,m,f'r:q {n}:e:st r:e r:e {n}:q.:ten')
    dynamics(p,73,'mp',4)
put('tr1',73,'r:q B4:e:gr C5:h.:ts');put('tr1',74,'C5:h.:te Bb4:e:ss Ab4:e:se');put('tr1',75,join(tri('F4:e:ss G4:e Ab4:e'),seq('C5:h.:ts')));put('tr1',76,'C5:h.:te:se r:q');words('tr1',73,'Flugelhorn solo',4);dynamics('tr1',73,'mf',4)
s2_vocal('vo1',77,join(seq('r:e Eb4:e Eb4:e F4:e Gb4:e F4:e:ts'),tri('F4:e:te Eb4:e Db4:e')),['う','っと','う','し','い','ー','じゃ','な'])
s2_vocal('vo1',78,'Cb4:w',['い']);s2_vocal('vo2',78,'r:q Ab3:q Bb3:q Cb4:q',['う','っと','う'])
s2_vocal('vo1',79,join(seq('r:e Db4:e Db4:e Eb4:e F4:e Eb4:e:ts'),tri('Eb4:e:te Db4:e Cb4:e')),['じ','ぶ','ん','ご','と','ー','ば','か'])
s2_vocal('vo2',79,'Ab3:q r:q r:h',['しい']);s2_vocal('vo1',80,'Db4:w',['り'])
s2_vocal('vo2',80,'r:q Bb3:e Bb3:e Cb4:e Bb3:e Cb4:e Db4:e',['じ','ー','ぶ','ん','ご','と'])
s2_vocal('vo1',81,join(seq('r:e Gb4:e Gb4:e Gb4:e Gb4:e Bb4:e:ts'),tri('Bb4:e:te Ab4:e Gb4:e')),['し','ら','じ','ら','し','ー','い','の'])
s2_vocal('vo2',81,join(seq('r:h r:e Eb4:e:ts'),tri('Eb4:e:te Db4:e Cb4:e')),['し','ー','い','の'])
s2_vocal('vo1',82,'Ab4:h. Gb4:q',['よ','め']);s2_vocal('vo2',82,'Cb4:h. r:q',['よ'])
s2_vocal('vo1',83,join(seq('F4:q. F4:e Bb4:e Ab4:e:ts'),tri('Ab4:e:te Gb4:e F4:e')),['も','あ','わ','さ','ー','な','い'])
s2_vocal('vo1',84,'Gb4:h r:e D4:q.',['で','Ah']);s2_vocal('vo2',84,'Bb3:e Cb4:e Db4:e Db4:e r:e Bb3:q.',['あ','わ','さ','ない','で'])
s2_vocal('vo2',85,join(seq('r:e Eb4:e Eb4:e F4:e Gb4:e F4:e:ts'),tri('F4:e:te Eb4:e Db4:e')),['わ','か','っ','ちゃ','く','ー','れ','な'])
s2_vocal('vo1',86,'r:q Ab3:q Bb3:q Cb4:q',['そん','な','き']);s2_vocal('vo2',86,'Cb4:w',['い'])
s2_vocal('vo1',87,'Ab3:q r:q r:h',['み'])
s2_vocal('vo2',87,join(seq('r:e Db4:e Db4:e Eb4:e F4:e Gb4:e:ts'),tri('Gb4:e:te Gb4:e Ab4:e')),['き','み','に','い','え','ー','る','こ'])
s2_vocal('vo1',88,'r:q Db4:e Db4:e Cb4:e Bb3:e Cb4:e Db4:e:ts',['い','え','る','こ','と','は']);s2_vocal('vo2',88,'Bb4:w',['と'])
s2_vocal('vo1',89,'Db4:q:te r:q r:h',['ー'])
s2_vocal('vo2',89,join(seq('r:e Gb4:e Gb4:e Gb4:e Gb4:e Bb4:e:ts'),tri('Bb4:e:te Ab4:e Gb4:e')),['ひ','と','つ','も','な','ー','かっ','た'])
s2_vocal('vo1',90,'r:h r:q Ab4:q',['た']);s2_vocal('vo2',90,'Ab4:h. Bb3:q',['た','た'])
for m,n in [(85,'F4'),(87,'G4'),(89,'Eb4')]:put('tr1',m,n+':w')
for m,n in [(86,'F4'),(88,'Eb4'),(90,'F4')]:put('tr1',m,f'r:q {n}:e:st r:e r:e {n}:q.:ten')
for m,n in [(85,'Gb3+Bb3'),(87,'Ab3+Cb4'),(89,'Gb3+Bb3')]:put('tb',m,n+':w')
for m,n in [(86,'Ab3+Cb4'),(88,'Gb3+Bb3'),(90,'Ab3+Cb4')]:put('tb',m,f'r:q {n}:e:st r:e r:e {n}:q.:ten')
for p in ('tr1','tb'):dynamics(p,85,'mp')
TRANSPOSE_CHANGES['xy',85]=(0,0,0);SOUND_PROGRAM_CHANGES['xy',85]=12;words('xy',85,'Vibraphone')
put('xy',85,'Bb4+Eb5:h:ts Bb4+Eb5:e:te F5:e Gb5:e Ab5:e')
put('xy',86,'Cb5+Eb5+Bb5:q. Ab5:e:ts Ab5:q:te Gb5:q')
put('xy',87,join(seq('Ab4+Cb5+F5:q. Ab4:e:ts Ab4:e:te Db5:e'),tri('Cb5:e Bb4:e Ab4:e')))
put('xy',88,'Bb4:q. Db5:e:ts Db5:q:te Gb5:q')
put('xy',89,join(seq('r:e Gb5:e:ss Gb5:e Gb5:e Gb5:e Cb6:e:ts'),tri('Cb6:e:te Ab5:e Gb5:e')))
put('xy',90,'Ab5:h.:se Gb5:q');words('xy',85,'Vibraphone');dynamics('xy',85,'mf')
# ---- 结束：02_extend_90.py ----

# ---- 原录入段：02_extend_103.py ----
"""PDF40: measures 91–103."""
SYSTEMS.update({91,98});REHEARSALS.update({94:'H',102:'I'});TEMPOS[92]=99;words('pic',91,'rit.')
for p,notes in [('tr1',['E4','F4','G4']),('tb',['F3+Bb3','F3+Bb3','Gb3+Db4']),('bt',['Bb2','Eb3','Eb3'])]:
    for m,n in zip((91,92,93),notes):put(p,m,n+':w'+(':acc' if m>91 else ''))
    dynamics(p,93,'mf');wedge(p,93,'crescendo');wedge(p,93,'stop',16)
dynamics('bt',91,'mp')
put('xy',91,'F5:h Bb4+D5:h');put('xy',92,'Gb4+Eb5:w');put('xy',93,'Eb5+Bb5:w')
for p in ('pf','gt'):
    for m in range(91,104):put(p,m,'slash:q slash:q slash:q slash:q')
    for m,c in [(91,'Bb7'),(92,'Ebm7'),(93,'Ebm7'),(94,'Abm7'),(95,'Db9'),(96,'Gbmaj7'),(97,'Cb6'),(98,'Fdim7'),(99,'Bb7'),(100,'Ebm7'),(101,'Gdim7'),(102,'Abm9'),(103,'Db7')]:direction(p,m,'harmony',c)
words('pf',94,'ad-lib solo')
for m in range(91,104):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s2_vocal('vo1',91,join(seq('F4:q. F4:e Ab4:e Gb4:e:ts'),tri('Gb4:e:te Gb4:e Ab4:e')),['だ','そ','れ','だ','ー','け','だ'])
s2_vocal('vo1',92,'Gb4:w',['よ'])
s2_vocal('vo2',91,join(seq('D4:q. D4:e F4:e Eb4:e:ts'),tri('Eb4:e:te Eb4:e D4:e')),['だ','そ','れ','だ','ー','け','だ'])
s2_vocal('vo2',92,'Eb4:w',['よ'])
s2_vocal('vo1',101,'r:h r:q Db4:q',['あ']);s2_vocal('vo2',101,'r:h r:q Cb4:q',['あ'])
s2_vocal('vo1',102,'Bb4:w',['あ']);s2_vocal('vo2',102,'Gb4:w',['あ'])
s2_vocal('vo1',103,join(tri('Bb4:e Ab4:e Gb4:e'),seq('F4:e Gb4:e F4:e Gb4:e:ts'),tri('Gb4:e:te F4:e Eb4:e')),['あ','め','が','フ','ロ','ン','ト','ー','ガ','ラ'])
for p in ('hn12','hn34'):
    put(p,102,'r:h r:q Bb4:q:ss');put(p,103,'F5:h Eb5:h');dynamics(p,102,'mf',12)
put('cy',101,'u:w:tr:ls');words('cy',101,'Suspended Cymbal');dynamics('cy',101,'p');wedge('cy',101,'crescendo');wedge('cy',101,'stop',16)
put('cy',102,'u:q:ls r:q r:h');dynamics('cy',102,'mf')
put('v1',101,join(tri('Bb3:e:ss Cb4:e C4:e'),seq('Db4:e D4:e:se Eb4:e:ss Fb4:e F4:e Gb4:e:se')))
put('v2',101,'r:h r:e G3:e:ss Ab3:e A3:e:se')
put('va',101,'r:q Db3:e:ss D3:e:se Eb3:e:ss Fb3:e F3:e Gb3:e:se')
for p,off in [('v1',0),('v2',10),('va',4)]:dynamics(p,101,'mp',off);wedge(p,101,'crescendo',off);wedge(p,101,'stop',16)
put('v1',102,'Bb4:h.:ss Cb5:q:se');put('v1',103,'Db5:h:ts Db5:e:te Eb5:e:ss F5:e Gb5:e:se')
put('v2',102,'Bb3:h.:ss Cb4:q:se');put('v2',103,'Db4:h:ts Db4:e:te Eb4:e:ss F4:e Gb4:e:se')
put('va',102,'Gb3:w');put('va',103,'F3:q:ss Ab3:q Bb3:q:se Eb4:q:ss')
put('vc',102,'Ab2:w');put('vc',103,'Db3:w')
put('cb',102,'Ab2:q Bb2:q Cb3:q Eb3:q');put('cb',103,'Db3:q Cb3:q Bb2:q Ab2:q');words('cb',102,'pizz.')
for p in ('v1','v2','va','vc','cb'):dynamics(p,102,'mf')
# ---- 结束：02_extend_103.py ----

# ---- 原录入段：02_extend_109.py ----
"""PDF41: measures 104–109; manually read from score images."""
SYSTEMS.add(104);TEMPOS[109]=96
for p in ('fl','ob'):
    put(p,105,'Eb5:e:ss D5:s:se r:s Db5:e:ss D5:s:se r:s Bb5:e:ten Bb5:q:ten Gb5:e:ten');dynamics(p,105,'mf')
    put(p,106,'Ab5:h r:q Eb5:e Eb5:e')
    put(p,107,join(seq('D5:q. r:e'),tri('D5:e:ss Eb5:e F5:e:se'),seq('r:q')))
    n='Ab5' if p=='fl' else 'D5+Ab5'
    put(p,108,join(seq('r:e D5:e:st Eb5:e:ten D5:e:st'),tri(' '.join([n+':e:acc']*3)),tri(' '.join([n+':e:acc']*3))))
    wedge(p,108,'crescendo',8);wedge(p,108,'stop',16)
words('ob',105,'1.')
put('cl',106,'r:h r:q F4:e F4:e');dynamics('cl',106,'mf',12);words('cl',106,'1.',12)
put('cl',107,join(seq('E4:q. r:e'),tri('E4:e:ss F4:e G4:e:se'),seq('r:q')))
put('cl',108,join(seq('r:e C5:e:st Db5:e:ten C5:e:st'),tri('C5+G5:e:acc C5+G5:e:acc C5+G5:e:acc'),tri('C5+G5:e:acc C5+G5:e:acc C5+G5:e:acc')))
wedge('cl',108,'crescendo',8);wedge('cl',108,'stop',16)
for p in ('hn12','hn34'):put(p,104,'Ab4:w:se')
put('tr1',108,'r:q r:e E5:e:ts E5:h:te');words('tr1',108,'Trumpet',6);words('tr1',108,'Shake',8)
put('tr23',108,'r:q r:e G4+Bb4:e:ts G4+Bb4:h:te')
put('tb',108,'Bb2+F3:w');put('bt',108,'Bb1:w')
for p in ('tr1','tr23','tb','bt'):
    off=6 if p.startswith('tr') else 0
    dynamics(p,108,'sf',off);wedge(p,108,'crescendo',off);wedge(p,108,'stop',16)
for p in ('pf','gt'):
    for m in range(104,108):put(p,m,'slash:q slash:q slash:q slash:q')
    put(p,108,join(seq('slash:q slash:q'),tri('slash:e slash:e slash:e'),tri('slash:e slash:e slash:e')))
    put(p,109,'slash:w:acc')
    for m,c in [(104,'Gbmaj7'),(105,'Cbmaj7'),(106,'Fdim7'),(107,'Bbb9'),(109,'Ebm6add9')]:direction(p,m,'harmony',c)
for m in range(104,110):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s2_vocal('vo1',104,'Db4:w',['ス'])
s2_vocal('vo2',104,'r:e Bb3:e Bb3:e Cb4:e Db4:e Db4:e Db4:e Bb3:e',['つ','た','い','お','ち','て','く'])
s2_vocal('vo1',105,'Eb4:e D4:e C#4:e D4:e Bb4:e Bb4:q Gb4:e',['あ','な','た','の','と','い','き'])
s2_vocal('vo2',105,'Cb4:e Bb3:e A3:e Bb3:e Gb4:e Gb4:q Eb4:e',['あ','な','た','の','と','い','き'])
s2_vocal('vo1',106,'Ab4:h. Eb4:e Eb4:e',['が','ほ','ほ']);s2_vocal('vo2',106,'F4:h. r:q',['が'])
s2_vocal('vo1',107,join(seq('D4:h'),tri('D4:e Eb4:e F4:e:ts'),seq('F4:q:te')),['に','きょ','り','の','ー'])
s2_vocal('vo2',107,join(seq('r:e Bb3:e Bb3:e Bb3:e'),tri('Bb3:e Cb4:e Bb3:e:ts'),seq('Bb3:q:te')),['ふ','れ','る','きょ','り','の','ー'])
s2_vocal('vo1',108,join(seq('r:e D4:e Eb4:e D4:e'),tri('Ab4:e Ab4:e Ab4:e'),tri('Ab4:e Ab4:e Ab4:e')),['い','い','わ','け','に','さ','せ','て','よ'])
s2_vocal('vo2',108,join(seq('r:e Bb3:e Cb4:e Bb3:e'),tri('F4:e F4:e F4:e'),tri('F4:e F4:e F4:e')),['い','い','わ','け','に','さ','せ','て','よ'])
es=seq('r:q u:q r:h');es[1].update({'display':'B4','notehead':'x'});s2_vocal('vo1',109,es,['Ah'])
put('v1',104,'Bb5:h Gb5:h');put('v2',104,'Bb4:h Gb4:h');put('va',104,'Db4:h:se Db4:h');put('vc',104,'Ab3:h Gb2:h');put('cb',104,'Gb2:q Ab2:q Bb2:q Db3:q')
put('v1',105,'Eb5:e:ss D5:s:se r:s Db5:e:ss D5:s:se r:s Bb5:e:ten Bb5:q:ten Gb5:e:ten')
put('v2',105,'Eb4:e:ss D4:s:se r:s Db4:e:ss D4:s:se r:s Bb4:e:ten Bb4:q:ten Gb4:e:ten')
put('va',105,'Cb4:e:ss Bb3:s:se r:s Bb3:e:ss Cb4:s:se r:s Gb4:e:ten Gb4:q:ten Eb4:e:ten')
for p in ('v1','v2','va'):words(p,105,'espressivo')
put('vc',105,'Cb3:w');put('cb',105,'Cb3:q Gb3:q Eb3:q Cb3:q')
put('v1',106,'Ab5:w');put('v2',106,'Ab4:w');put('va',106,'D4:q:ss Cb4:q D4:h:se');put('vc',106,'F3:w');put('cb',106,'F2:q Gb2:q Ab2:q F2:q')
put('v1',107,'F5:w');put('v2',107,'D5:w');put('va',107,'F4:w');put('vc',107,'Bb3:h Bb2:h');put('cb',107,'Bb2:q Bb2:q F2:q Bb2:q')
for p,n in [('v1','D5'),('v2','F4'),('va','Bb3'),('vc','Bb2'),('cb','Bb2')]:
    put(p,108,n+':w:tr');wedge(p,108,'crescendo');wedge(p,108,'stop',16);dynamics(p,108,'ff',15)
words('cb',108,'arco')
# ---- 结束：02_extend_109.py ----

# ---- 原录入段：02_extend_115.py ----
"""PDF42: measures 110–115."""
SYSTEMS.add(110);REHEARSALS.update({110:'J',114:'K'});TEMPOS.update({110:106,113:121,115:137});TIME_CHANGES.update({112:(2,4),113:(4,4)})
for p,ns in [('fl','Bb5 F5 Bb5 D6 Bb5 D6 F6 D6 Eb6 F6 Gb6 Ab6'),('ob','Bb4 F4 Bb4 D5 Bb4 D5 F5 D5 Eb5 F5 Gb5 Ab5'),('cl','E4+C5 C4+G4 E4+C5 G4+E5 E4+C5 G4+E5 Bb4+G5 G4+E5 Ab4+F5 Bb4+G5 C5+Ab5 D5+Bb5'),('v1','Bb4 F4 Bb4 D5 Bb4 D5 F5 D5 Eb5 F5 Gb5 Ab5'),('v2','D4 Cb4 D4 F4 D4 F4 Ab4 F4 Gb4 Ab4 Bb4 Cb5'),('va','Bb3 F3 Bb3 D4 Bb3 D4 F4 D4 Eb4 F4 Gb4 Ab4')]:
    nn=ns.split();es=[]
    for i in range(0,12,3):es+=tri(' '.join(n+':e:ten' for n in nn[i:i+3]))
    put(p,113,es);dynamics(p,113,'f');wedge(p,113,'crescendo');wedge(p,113,'stop',16)
for p,n in [('fl','Bb6'),('ob','Bb5'),('cl','F5+C6')]:put(p,114,n+':e:acc r:e r:q r:h');dynamics(p,114,'ff')
for p in ('hn12','hn34'):
    es=seq('r:h r:q Bb3:q:acc');es[-1]['gliss_start']=True;put(p,115,es);dynamics(p,115,'f',12)
for p,n in [('tb','Bb3+D4'),('bt','F3'),('tu','Bb1')]:
    put(p,110,n+':w:acc');put(p,111,n+':w:acc:ts');put(p,112,n+':h:te');put(p,113,n+':w:acc')
    dynamics(p,110,'mf');wedge(p,110,'crescendo');wedge(p,110,'stop',8);wedge(p,110,'diminuendo',8);wedge(p,110,'stop',16)
    wedge(p,111,'crescendo');wedge(p,112,'stop',8);dynamics(p,113,'sfp');wedge(p,113,'crescendo');wedge(p,113,'stop',16)
for p,n in [('tb','Bb3+Eb4'),('bt','Gb3'),('tu','Cb2')]:
    put(p,114,n+':w:acc');dynamics(p,114,'f');wedge(p,114,'diminuendo');wedge(p,114,'stop',16)
for p,n in [('tb','Bb3+D4'),('bt','F3'),('tu','Bb1')]:
    put(p,115,'r:q r:e '+n+':e:acc:ts:ss '+n+':h:te');wedge(p,115,'crescendo',6)
for m,d in [(110,'w'),(111,'w'),(112,'h')]:put('ti',m,'Bb2:'+d+':tr:acc')
dynamics('ti',110,'mf');wedge('ti',110,'crescendo');wedge('ti',110,'stop',8);wedge('ti',110,'diminuendo',8);wedge('ti',110,'stop',16)
wedge('ti',111,'crescendo');wedge('ti',112,'stop',8)
put('ti',113,'Bb2:q:acc r:q r:h');dynamics('ti',113,'f')
for m in range(110,116):
    put('pf',m,' '.join(['slash:q']*(2 if m==112 else 4)));put('pf',m,[{'forward':True,'dur':Fraction(8 if m==112 else 16)}],2)
for m,c in [(110,'Bb7sus4'),(111,'Bb7'),(114,'Cbmaj7'),(115,'Bb7')]:direction('pf',m,'harmony',c)
put('gt',114,'slash:w:acc');direction('gt',114,'harmony','Cbmaj7')
put('gt',115,'r:q r:e slash:e:acc:ts slash:h:te');direction('gt',115,'harmony','Bb7',6)
for p,n1,n2 in [('v1','Bb4','D5'),('v2','D4','F4'),('va','Bb3','D4'),('vc','Bb2','Bb2'),('cb','Bb2','Bb2')]:
    for m,n,d in [(110,n1,'w'),(111,n2,'w'),(112,n2,'h')]:
        es=seq(n+':'+d+':acc'+(':ts' if m==111 else ':te' if m==112 else '')+(':tr' if p in ('vc','cb') else ''))
        if p not in ('vc','cb'):es[0]['trill']=True
        put(p,m,es)
    dynamics(p,110,'mf');wedge(p,110,'crescendo');wedge(p,110,'stop',8);wedge(p,110,'diminuendo',8);wedge(p,110,'stop',16)
    wedge(p,111,'crescendo');wedge(p,112,'stop',8)
for p in ('vc','cb'):
    put(p,113,'Bb2:w:acc');dynamics(p,113,'f');wedge(p,113,'crescendo');wedge(p,113,'stop',16)
for p,n in [('v1','Bb5'),('v2','Eb5'),('va','Gb4'),('vc','Cb3'),('cb','Cb3')]:
    put(p,114,n+':w:tr:acc');dynamics(p,114,'ff');wedge(p,114,'diminuendo');wedge(p,114,'stop',16)
for p,n in [('v1','Ab5'),('v2','D5'),('va','F4'),('vc','Bb2'),('cb','Bb2')]:
    put(p,115,'r:q r:e '+n+':e:tr:acc:ts '+n+':h:tr:te');wedge(p,115,'crescendo',6);wedge(p,115,'stop',16)
# ---- 结束：02_extend_115.py ----

# ---- 原录入段：02_extend_124.py ----
"""PDF43: measures 116–124; reduced systems retain silent orchestral parts."""
SYSTEMS.update({116,120});TEMPOS.update({116:124,120:125});TIME_CHANGES.update({119:(5,4),120:(4,4)});REHEARSALS[120]='L'
words('hn12',116,'Straight eighth notes')
for p in ('hn12','hn34'):
    es=seq('Bb4:e:acc r:e r:q r:h');es[0]['gliss_stop']=True;put(p,116,es)
words('hn12',116,'Straight eighth notes')
put('tu',116,'Eb2:e:acc:se r:e r:q r:h');wedge('tu',116,'stop')
for p,ns in [('tr1',['F5','Eb5','E5','Ab5','Bb5','C6']),('tr23',['F4+F5','Eb4+Eb5','E4+E5','Ab4+Ab5','Bb4+Bb5','C5+C6']),('tb',['Eb3','Db3','D3','Gb3','Ab3','Bb3']),('bt',['Eb3','Db3','D3','Gb3','Ab3','Bb3'])]:
    a,b,c,d,e,f=ns
    for m in (116,118):
        put(p,m,f'{a}:e:acc:st {b}:e:st {c}:e:st {a}:e:st {d}:e.:acc:ss {e}:s:st:se r:e {e}:e:acc:ts:ss')
    put(p,117,f'{e}:e:te {d}:e:st:se r:s {e}:s:acc:st r:e {e}:e:acc:ss {d}:e:st:se {a}:e:acc:ss {b}:e:st:se')
    put(p,119,f'{e}:e:te {d}:e:st:se r:s {e}:s:acc:st r:e {f}:e:acc:ss {e}:e:st:se {f}:e:acc {f}:e:st r:q')
    dynamics(p,116,'f')
for p in ('tb','bt'):
    data[p][116][1][0]['slur_stop']=True;wedge(p,116,'stop')
words('tb',116,'a2')
for m in (116,117,118):put('pf',m,'slash:q slash:q slash:q slash:q')
put('pf',119,'slash:q slash:q slash:e slash:e slash:e slash:e r:q')
direction('pf',116,'harmony','Ebm7');direction('pf',119,'harmony','Bb7',8)
put('gt',116,'Eb4:e:st Db4:e:st D4:e:st Eb4:e:st Gb4:e.:ten Ab4:s:st r:e G4:e:gr Ab4:e:ten:ts')
put('gt',117,'Ab4:e:te Gb4:e:st r:s Ab4:s:st r:e Ab4:e:ten Gb4:e:st Eb4:e:ten Db4:e:st')
put('gt',118,'D4:e:gr Eb4:e:st Db4:e:st D4:e:st Eb4:e:st Gb4:e.:ten Ab4:s:st r:e G4:e:gr Ab4:e:ten:ts')
put('gt',119,'Ab4:e:te Gb4:e:st r:s Ab4:s:st r:e slash:e slash:e slash:e slash:e r:q')
direction('gt',116,'harmony','Ebm7');direction('gt',119,'harmony','Bb7',8)
for p,ns in [('fl','Eb6 Db6 Eb6 F6 Gb6 Ab6'),('ob','Eb5 Db5 Eb5 F5 Gb5 Ab5'),('cl','F5 Eb5 F5 G5 Ab5 Bb5'),('bs','Eb4 Db4 Eb4 F4 Gb4 Ab4')]:
    a,b,c,d,e,f=ns.split();put(p,123,f'r:h r:e {a}:s:ss {b}:s:se {c}:s:ss {d}:s {e}:s {f}:s:se');dynamics(p,123,'f',10)
    if p!='fl':words(p,123,'a2',10)
put('bd',120,'u:q:ls r:q r:h');dynamics('bd',120,'f')
put('cy',120,'u:w:ls');dynamics('cy',120,'f');words('cy',120,'Crash Cymbals')
for p in ('pf','gt'):
    for m in (120,122,124):
        put(p,m,'slash:h'+(':acc' if m==120 else '')+' slash:h');direction(p,m,'harmony','Cbmaj7');direction(p,m,'harmony','Bb7',8)
    for m in (121,123):
        put(p,m,'slash:q slash:q slash:e. slash:s r:s slash:e.')
        for off,c in [(0,'Ebm7'),(4,'Fdim7'),(8,'Gbmaj7'),(13,'Bb7')]:direction(p,m,'harmony',c,off)
for m in range(116,125):put('pf',m,[{'forward':True,'dur':Fraction(20 if m==119 else 16)}],2)
s2_vocal('vo1',120,'r:q Bb4:q F4:e. Ab4:s:ts Ab4:e:te Gb4:e:ts',['あ','き','た','ー','わ'])
s2_vocal('vo2',120,'r:q Gb4:q D4:e. D4:s:ts D4:e:te Eb4:e:ts',['あ','き','た','ー','わ'])
s2_vocal('vo1',121,'Gb4:q:te r:e Eb4:s F4:s Gb4:e F4:s Eb4:s:ts Eb4:e:te Db4:e',['ー','す','て','ぜ','り','ふ','ー','で'])
s2_vocal('vo2',121,'Eb4:q:te r:q r:h',['ー'])
s2_vocal('vo1',122,'Eb4:e Db4:e Eb4:e Bb4:e Ab4:e. Gb4:s:ts Gb4:e:te Bb4:e:ts',['ぜ','っ','こ','う','ハ','イ','ー','ウェイ'])
s2_vocal('vo1',123,'Bb4:h:te r:h',['ー'])
s2_vocal('vo2',123,'r:q F4:q Gb4:e. Ab4:s:ts Ab4:e:te F4:e',['High','-','way','ー','ー'])
s2_vocal('vo1',124,'r:q Bb4:q Cb5:e. Db5:s:ts Db5:e:te Bb4:e:ts',['わ','た','し','ー','の'])
s2_vocal('vo2',124,'Eb4:q Gb4:q Ab4:e. Gb4:s:ts Gb4:e:te F4:e',['Night','わ','た','し','ー','の'])
for m in (120,124):
    for p,a,b in [('v1','Eb5','F5'),('v2','Eb4','F4'),('va','Cb4','Bb3'),('vc','Cb3','Bb2')]:
        if m==124 and p=='vc':continue
        es=seq(f'r:q {a}:e:acc r:e r:q {b}:e:acc r:e')
        for ev in es:
            if ev.get('art'):ev['articulations'].append('falloff')
        put(p,m,es)
        if m==120:dynamics(p,m,'f',4)
for p,ns in [('v1',['Gb5','Ab5','Bb5','D6']),('v2',['Gb4','Ab4','Bb4','D5']),('va',['Eb4','F4','Db4','F4']),('vc',['Eb2','F2','Gb2','Bb2'])]:
    a,b,c,d=ns;put(p,121,f'{a}:q:ten {b}:q:ten {c}:e.:ten {c}:s:st r:s {d}:e.:ten')
put('v1',122,'Eb6:q:ss Gb6:q:se F6:e.:ten Db6:s:st r:e Bb5:e:ts')
put('v2',122,'Eb5:q:ss Gb5:q:se F5:e.:ten Db5:s:st r:e Bb4:e:ts')
put('va',122,'Gb4:h Ab4:e.:ten F4:s:st r:e Db4:e:ts')
put('vc',122,'Cb3:q:ss Eb3:q:se Gb3:q:ss Cb3:q:se')
put('v1',123,'Bb5:h:te:ts Bb5:e:te Eb5:s:ss Db5:s:se Eb5:s:ss F5:s Gb5:s Ab5:s:se')
put('v2',123,'Bb4:h:te:ts Bb4:e:te Eb4:s:ss Db4:s:se Eb4:s:ss F4:s Gb4:s Ab4:s:se')
put('va',123,'Db4:q:te Cb4:q Db4:e Cb4:s:ss Bb3:s:se Cb4:s:ss Db4:s Eb4:s F4:s:se')
put('vc',123,'Eb3:q:ten F3:q:ten Gb3:e.:ten G3:s:ten:ts G3:s:te:ten Bb3:e.:ten')
put('vc',124,'Cb3:q:ss Gb2:q:se Bb2:q:ss F3:q:se')
for m in (120,122,124):put('cb',m,'Cb3:q Cb3:q Bb2:q Bb2:q')
for m in (121,123):put('cb',m,'Eb3:q F3:q Gb3:q r:s Bb2:e.')
words('cb',120,'pizz.');words('cb',120,'marc.');dynamics('cb',120,'f')
# ---- 结束：02_extend_124.py ----

# ---- 原录入段：02_extend_132.py ----
"""PDF44: measures 125–132."""
SYSTEMS.update({125,129});TEMPOS[129]=127;REHEARSALS[129]='M'
for p,ns in [('fl','Db6 Cb6 Bb5 Ab5 Gb5 Ab5'),('ob','Db6 Cb6 Bb5 Ab5 Gb5 Ab5'),('cl','Eb5 Db5 C5 Bb4 Ab4 Bb4'),('bs','Db4 Cb4 Bb3 Ab3 Gb3 Ab3')]:
    a,b,c,d,e,f=ns.split();put(p,125,f'r:h r:e {a}:s:ss {b}:s {c}:s {d}:s {e}:s:se {f}:s')
for p,a,b,c in [('fl','Bb5','Eb5','Gb5'),('bs','Bb3','Eb3','Gb3')]:put(p,126,f'{a}:q.:ss {b}:e {c}:h:se');wedge(p,126,'diminuendo',8);wedge(p,126,'stop',16)
for p,a,b,c in [('ob','Db5','Bb4','Cb5'),('cl','Eb4','C4','Db4')]:
    put(p,126,f'r:h r:q {a}:q:ss');put(p,127,f'{b}:s {c}:s {a}:q.:se r:h');wedge(p,127,'diminuendo',2);wedge(p,127,'stop',8)
def s2_hits(a,b,short=False,arts=True):
    f=':acc:st' if arts else ''
    middle=f'{b}:e{f} r:s r:e' if short else f'{b}:q{f}'
    return f'{a}:s{f} {a}:s{f} r:s {a}:s{f} r:s {b}:s{f} {b}:s{f} r:s '+middle+f' {b}:s{f} {b}:s{f} r:e'
# Short middle attacks consume two units followed by a 16th and eighth rest:
# they begin at unit 8, with the final two 16ths at unit 13 (instead of 12).
def s2_short_hits(a,b):
    return f'{a}:s:acc:st {a}:s:acc:st r:s {a}:s:acc:st r:s {b}:s:acc:st {b}:s:acc:st r:s {b}:s:acc:st r:s r:e {b}:s:acc:st {b}:s:acc:st r:e'
for p,a,b in [('pic','Eb5','D5'),('fl','Eb5','D5'),('ob','F4','F4'),('cl','C5','C5'),('bs','Bb2','Bb2')]:put(p,128,s2_hits(a,b));dynamics(p,128,'f')
for p in ('pf','gt'):
    put(p,125,'slash:q slash:q slash:e. slash:s r:s slash:e.')
    for off,c in [(0,'Ebm7'),(4,'Fdim7'),(8,'Gbmaj7'),(13,'Bb7')]:direction(p,125,'harmony',c,off)
    for m,c in [(126,'Abm7'),(127,'Fm7b5')]:put(p,m,'slash:q slash:q slash:q slash:q');direction(p,m,'harmony',c)
    put(p,128,s2_hits('slash','slash'));direction(p,128,'harmony','Bb7add11omit3');direction(p,128,'harmony','Bb7',5)
s2_vocal('vo1',125,'Bb4:h:te r:h',['ー'])
s2_vocal('vo2',125,'F4:q r:e F4:s Gb4:s Gb4:e Ab4:s Gb4:s:ts Gb4:s:te Gb4:s F4:e',['ー','し','ら','ない','あ','な','ー','た','に'])
s2_vocal('vo1',126,'Bb4:q. Eb4:e Gb4:h:ts',['な','った','の']);s2_vocal('vo2',126,'r:h r:q Eb4:q',['そう'])
s2_vocal('vo1',127,'Gb4:h.:te r:s Eb4:s F4:s Gb4:s',['ー','そ','れ','じゃ'])
s2_vocal('vo2',127,'D4:s Eb4:s F4:e:ts F4:h:te r:q',['か','も','ね','ー'])
s2_vocal('vo1',128,'Ab4:s Ab4:s r:s Ab4:s r:q r:q Cb5:s Bb4:s r:e',['keep','a','way','to','night'])
s2_vocal('vo2',128,'r:q r:s Ab4:s Ab4:s r:s Ab4:s r:s r:e F4:s F4:s r:e',['keep','a','way','to','night'])
for p,ns in [('v1',['Gb5','Ab5','Bb5','Gb5','D6']),('v2',['Gb4','Ab4','Bb4','Gb4','D5']),('va',['Eb4','F4','Db4','Db4','F4']),('vc',['Eb3','F3','Gb3','Gb3','Bb3'])]:
    a,b,c,d,e=ns;put(p,125,f'{a}:q:ten {b}:q:ten {c}:e.:ten {d}:s:st r:s {e}:e.:ten')
put('cb',125,'Eb3:q F3:q Gb3:q r:s Bb2:e.')
for p,n in [('v1','Eb6'),('v2','Eb5'),('va','Gb4')]:put(p,126,n+':w:acc')
put('vc',126,'Ab3:q:ss Eb3:q Ab2:h:se');put('cb',126,'Ab2:q Ab2:q Ab2:q Ab2:q')
for p,a,b,c in [('v1','Ab5','Bb5','Cb6'),('v2','Ab4','Bb4','Cb5'),('va','Cb4','D4','Eb4')]:put(p,127,f'{a}:h.:acc r:s {a}:s:ss {b}:s {c}:s:se')
put('vc',127,'F2:q.:ss Cb3:e Gb3:e F3:q.:se');put('cb',127,'F2:q F2:q F2:q F2:q')
for p,a,b in [('v1','Eb6','D6'),('v2','Eb5','D5'),('va','F4','F4'),('vc','Bb2','Bb2'),('cb','Bb2','Bb2')]:put(p,128,s2_short_hits(a,b))
words('cb',128,'arco')
for p,ns in [('fl',['Eb5','Db5','D5','Gb5','Ab5','Bb5']),('tr1',['F5','Eb5','E5','Ab5','Bb5','C6']),('tr23',['F5','Eb5','E5','Ab5','Bb5','C6']),('tb',['Eb3','Db3','D3','Gb3','Ab3','Bb3']),('bt',['Eb3','Db3','D3','Gb3','Ab3','Bb3']),('cb',['Eb3','Db3','D3','Gb3','Ab3','Bb3'])]:
    a,b,c,d,e,f=ns
    for m in (129,131):put(p,m,f'{a}:e:acc:st {b}:e:st {c}:e:st {a}:e:st {d}:e.:acc:ss {e}:s:st:se r:e {e}:e:acc:ts:ss')
    put(p,130,f'{e}:e:te {d}:e:st:se r:s {e}:s:acc:st r:e {e}:e:acc:ss {d}:e:st:se {a}:e:acc:ss {b}:e:st:se')
    put(p,132,f'{e}:e:te {d}:e:st:se r:s {e}:s:acc:st r:e {f}:e:acc:ss {e}:e:st:se {b}:e:acc:ss {c}:e:st:se');dynamics(p,129,'f')
words('tb',129,'a2')
for m in range(129,133):put('pf',m,'slash:q slash:q slash:q slash:q')
direction('pf',129,'harmony','Ebm7')
for p,o in [('gt',4),('va',3),('vc',2)]:
    a,b,c,d,e,f=[n+str(o) for n in ('Eb','Db','D','Gb','Ab','Bb')]
    for m in (129,131):
        ending=f'G{o}:e:gr {e}:e:ten:ts' if p=='gt' else f'{e}:e:acc:ts:ss'
        put(p,m,f'{a}:e:acc:st {b}:e:st {c}:e:st {a}:e:st {d}:e.:acc:ss {e}:s:st:se r:e '+ending)
    put(p,130,f'{e}:e:te {d}:e:st:se r:s {e}:s:acc:st r:e {e}:e:acc:ss {d}:e:st:se {a}:e:acc:ss {b}:e:st:se')
    extra=f'A{o}:e:gr ' if p=='gt' else ''
    put(p,132,f'{e}:e:te {d}:e:st:se r:s {e}:s:acc:st r:e '+extra+f'{f}:e:acc:ss {e}:e:st:se {b}:e:acc:ss {c}:e:st:se')
    if p!='gt':dynamics(p,129,'f')
direction('gt',129,'harmony','Ebm7')
for p,n in [('v1','Eb6'),('v2','Eb5')]:
    put(p,131,f'r:q {n}:h.:tr:ts');put(p,132,n+':w:tr:te');dynamics(p,131,'mf',4);wedge(p,131,'crescendo',4);wedge(p,131,'stop',16)
    dynamics(p,132,'f');wedge(p,132,'diminuendo');wedge(p,132,'stop',8);dynamics(p,132,'mp',8)
for m in range(125,133):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
# ---- 结束：02_extend_132.py ----

# ---- 原录入段：02_extend_143.py ----
"""PDF45: measures 133–143."""
SYSTEMS.update({133,139});REHEARSALS.update({133:'N',141:'O'});TEMPOS[133]=126
for m in range(133,144):put('pf',m,'slash:q slash:q slash:q slash:q');put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('pf',136,'slash:q slash:q r:e slash:q.')
put('pf',140,'slash:q slash:q r:e slash:e:st r:s slash:e.')
for m in range(133,144):put('gt',m,[{'forward':True,'dur':Fraction(16)}])
for m in (133,134,135):put('gt',m,join(seq('slash:h'),[{'forward':True,'dur':Fraction(8)}]))
put('gt',136,'slash:h r:e slash:q.');put('gt',140,'slash:h r:e slash:e:st r:s slash:e.')
words('gt',133,'clean sound')
for p in ('pf','gt'):
    for m,c in [(133,'Ebm9'),(134,'Abm7'),(135,'Db7'),(136,'Gbmaj9'),(137,'Ebm9'),(138,'Abm7'),(139,'Fm7b5'),(140,'Bb7sus4'),(141,'Ebm9'),(142,'Abm7'),(143,'Db7')]:direction(p,m,'harmony',c)
    direction(p,136,'harmony','Bb7',10);direction(p,140,'harmony','Bb7',10)
s2_vocal('vo2',133,'r:q r:e Bb3:s Bb3:s Bb3:e. Cb4:s:ts Cb4:e:te Db4:e',['こ','ど','く','は','ー','Long'])
s2_vocal('vo2',134,'Db4:q. Eb4:e Cb4:h',['time','no','see'])
s2_vocal('vo2',135,'r:e Gb4:e Gb4:e Eb4:e Eb4:e F4:e Eb4:e Db4:e',['き','み','の','お','か','げ','と'])
s2_vocal('vo2',136,'Cb4:q. Bb3:s Ab3:s Bb3:h',['し','った','の','さ'])
s2_vocal('vo2',137,'r:q r:e Bb3:s Bb3:s Bb3:e. Cb4:s:ts Cb4:e:te Db4:e',['お','な','じ','ゆ','ー','め'])
s2_vocal('vo2',138,'Db4:q. Eb4:e Cb4:h',['を','み','て'])
s2_vocal('vo2',139,'r:e F4:e F4:e F4:s F4:s:ts F4:e:te Eb4:e F4:e Eb4:e',['ま','ん','ぞ','く','ー','し','て','た'])
s2_vocal('vo2',140,'D4:q. Eb4:e F4:h',['ぼく','だ','った'])
s2_vocal('vo1',140,'r:h r:e Bb3:e:ts Bb3:s:te F4:e.',['よ','ー','く'])
s2_vocal('vo1',141,'Gb4:q. F4:s Gb4:s:ts Gb4:q:te r:s Gb4:s F4:s Eb4:s',['あ','な','た','ー','あ','い','に'])
s2_vocal('vo1',142,'Cb4:e Cb4:e Cb4:e Db4:s Eb4:s:ts Eb4:h:te',['き','て','く','れ','た','ー'])
s2_vocal('vo1',143,'r:e F4:e F4:e Gb4:s Ab4:s:ts Ab4:e:te Gb4:e F4:e Eb4:e',['こ','の','ハ','イ','ー','ウェ','イ','を'])
for p,start,run in [('fl','D5','Eb5 F5 Gb5 Ab5'),('cl','E4','F4 G4 Ab4 Bb4')]:
    nn=run.split();put(p,140,'r:h r:e '+start+':e:st '+nn[0]+':s:ss '+' '.join(n+':s' for n in nn[1:]));dynamics(p,140,'mf',10)
for p,n1,n2,n3,n4 in [('fl','Bb5','Eb5','Gb5','F5'),('cl','C5','F4','Ab4','G4')]:
    put(p,141,n1+':w:se');put(p,142,n2+':w');put(p,143,n3+':h '+n4+':h')
put('v1',139,'r:h r:q Cb5:q');put('v2',139,'r:h F4:h');put('va',139,'F3:e:ss Gb3:e Ab3:q Cb4:h:se');put('vc',139,'r:q F3:q:ss Cb3:q F2:q:se')
for p,off in [('v1',12),('v2',8),('va',0),('vc',4)]:dynamics(p,139,'mp',off);wedge(p,139,'crescendo',off);wedge(p,139,'stop',16)
put('v1',140,'Eb5:h r:e D5:e:st Eb5:s:ss F5:s Gb5:s Ab5:s')
put('v2',140,'Eb4:h r:e D4:e:st Eb4:s:ss F4:s Gb4:s Ab4:s')
for p,n in [('va','Bb3'),('vc','Bb2'),('cb','Bb2')]:put(p,140,f'{n}:h r:e {n}:e:st r:s {n}:e.:ten')
for p in ('v1','v2','va','vc','cb'):dynamics(p,140,'mf')
for p,n1,n2,n3,n4 in [('v1','Bb5','Eb5','Gb5','F5'),('v2','Bb4','Eb4','Gb4','F4')]:
    put(p,141,n1+':w:se');put(p,142,n2+':w');put(p,143,n3+':h:ss '+n4+':h:se')
dynamics('v2',141,'mf')
put('va',141,'Gb3:q.:ss Ab3:e:se Bb3:e:ss Cb4:e Db4:q:se');put('va',142,'Cb4:q:ss Bb3:q Cb4:h:se');put('va',143,'Ab3:q.:ss Bb3:e Cb4:h:se')
put('vc',141,'Eb2:h Eb3:h');put('vc',142,'Ab2:h Eb3:q:ss Ab2:q:se');put('vc',143,'Db3:w')
put('cb',141,'Eb3:q Bb2:q Eb3:q Bb3:q');put('cb',142,'Ab3:q Ab3:q Ab2:q Eb3:q');put('cb',143,'Db3:q Eb3:q F3:q Db3:q');words('cb',141,'pizz.')
# ---- 结束：02_extend_143.py ----

# ---- 原录入段：02_extend_148.py ----
"""PDF46: measures 144–148."""
SYSTEMS.add(144);REHEARSALS[148]='P'
for p,n in [('fl','Db5'),('cl','Eb4'),('v1','Db5'),('v2','Db4')]:
    nat=n.replace('b','');put(p,144,f'{n}:h r:e {nat}:q.:ten')
for p,a,b,c,d in [('fl','Eb5','F5','Gb5','Ab5'),('ob','Eb4','F4','Gb4','Ab4'),('cl','F4','G4','Ab4','Bb4'),('v1','Eb5','F5','Gb5','Ab5'),('v2','Eb4','F4','Gb4','Ab4')]:
    put(p,145,f'r:e {a}:e:ss {b}:e {c}:e:se {d}:e.:ten {c}:s:ten:ts {c}:e:te:ten {b}:e:ten')
words('ob',145,'1.',2);dynamics('ob',145,'mf',2)
for p,a,b,c in [('fl','Ab5','Bb5','Cb6'),('ob','Ab4','Bb4','Cb5'),('cl','Bb4','C5','Db5'),('v1','Ab5','Bb5','Cb6'),('v2','Ab4','Bb4','Cb5'),('va','Db4','Eb4','F4')]:
    put(p,146,f'{a}:e.:ten {b}:s:ten:ts {b}:e:te:ten {c}:e:ten:ts {c}:q.:te:ten {b}:s:ss {c}:s:se')
put('pic',146,'r:h r:q r:e Gb5:s:ss Ab5:s:se');dynamics('pic',146,'f',14)
for p in ('hn12','hn34'):
    put(p,145,'r:h r:e F4:e:ts F4:s:te C5:e.');dynamics(p,145,'mf',10);words(p,145,'a2',10)
    put(p,146,'Bb4+Db5:h Bb4+Eb5:h')
for p,n in [('tr1','F4'),('tb','Gb3+Bb3'),('bt','Eb3')]:
    put(p,145,n+':w');dynamics(p,145,'mf');wedge(p,145,'crescendo');wedge(p,145,'stop',16)
put('tr1',146,'F4:e:st r:s F4:s:st r:e F4:e:st r:q r:e C5:s:ss Db5:s:se')
put('tr23',146,'r:h r:q r:e Ab4:s:ss Bb4:s:se');words('tr23',146,'2.',14)
put('tb',146,'Ab3+Eb4:e:st r:s Ab3+Eb4:s:st r:e Ab3+Eb4:e:st r:q r:e Gb3:s:ss Ab3:s:se');words('tb',146,'1.',14)
put('bt',146,'Ab2:e:st r:s Ab2:s:st r:e Ab2:e:st r:h')
def s2_147(a,b):return f'{a}:e:acc:st {a}:e:acc:st {a}:e:acc:st {a}:e:acc:st r:e {b}:e:acc:st r:s {b}:e.:acc:ten'
for p,a,b in [('pic','Bb5','Bb5'),('fl','Eb6','D6'),('ob','Eb5+Bb5','D5+Bb5'),('cl','F5','E5'),('bs','Bb1+Bb2','Bb1+Bb2'),('hn12','C5+F5','C5+F5'),('hn34','C5+F5','C5+F5'),('tr1','F5','E5'),('tr23','G4+C5','G4+C5'),('tb','F3+Bb3','F3+Bb3'),('bt','Bb2','Bb2'),('tu','Bb1','Bb1'),('ti','Bb2','Bb2'),('v1','Eb6','D6'),('v2','Eb5','D5'),('va','F4','F4'),('vc','Bb2','Bb2'),('cb','Bb2','Bb2')]:
    es=seq(s2_147(a,b))
    if p in ('tr1','tr23','tb','bt','tu'):es[-1]['articulations'].append('falloff')
    put(p,147,es);dynamics(p,147,'f')
words('cb',147,'arco')
for p,a,b in [('tr1','F5','G5'),('tr23','C5','D5'),('tb','Bb3+Eb4','Bb3+D4'),('v1','Eb5','F5'),('v2','Eb4','F4'),('va','Cb4','Bb3'),('vc','Cb3','Bb2')]:
    es=seq(f'r:q {a}:e:acc r:e r:q {b}:e:acc r:e')
    for ev in es:
        if ev.get('art'):ev['articulations'].append('falloff')
    put(p,148,es);dynamics(p,148,'f',4)
words('tr23',148,'2.',4)
put('bd',148,'u:q:ls r:q r:h');dynamics('bd',148,'f');put('cy',148,'u:w:ls');dynamics('cy',148,'f')
for m in range(144,149):put('pf',m,'slash:q slash:q slash:q slash:q');put('pf',m,[{'forward':True,'dur':Fraction(16)}],2);put('gt',m,[{'forward':True,'dur':Fraction(16)}])
put('pf',144,'slash:q slash:q r:e slash:q.');put('gt',144,'slash:h r:e slash:q.')
for p in ('pf','gt'):
    put(p,147,s2_147('slash','slash'))
    for m,c in [(144,'Gbadd9'),(145,'Ebm9'),(146,'Abm7'),(147,'Bb7sus4'),(148,'Cbmaj7')]:direction(p,m,'harmony',c)
    for m,off in [(144,10),(147,10),(148,8)]:direction(p,m,'harmony','Bb7',off)
put('gt',148,'slash:h slash:h');direction('gt',148,'harmony','Cbmaj7');direction('gt',148,'harmony','Bb7',8)
s2_vocal('vo1',144,'Eb4:q. F4:s Eb4:s Db4:q r:q',['わ','た','っ','て'])
s2_vocal('vo1',145,'r:e Eb4:e Eb4:e F4:s Gb4:s:ts Gb4:e:te Gb4:e F4:e Eb4:e',['ふ','た','り','は','ー','じ','そ','く'])
s2_vocal('vo2',145,'r:e Bb3:e Bb3:e Db4:s Eb4:s:ts Eb4:e:te Eb4:e Db4:e Bb3:e',['ふ','た','り','は','ー','じ','そ','く'])
s2_vocal('vo1',146,'Ab4:e. Bb4:s:ts Bb4:e:te Cb5:e:ts Cb5:q:te r:e Ab4:s Gb4:s',['One','hund','-','red','ー','す','れ'])
s2_vocal('vo2',146,'Eb4:e. Gb4:s:ts Gb4:e:te Ab4:e:ts Ab4:q:te r:e F4:s Eb4:s',['One','hund','-','red','ー','す','れ'])
s2_vocal('vo1',147,'F4:e F4:e F4:e F4:e r:e F4:e r:s F4:e.',['ち','が','っ','て','い','く'])
s2_vocal('vo2',147,'Eb4:e Eb4:e Eb4:e Eb4:e r:e D4:e r:s D4:e.',['ち','が','っ','て','い','く'])
s2_vocal('vo1',148,'Bb4:h F4:e. Ab4:s:ts Ab4:e:te Gb4:e:ts',['い','わ','せ','ー','て'])
s2_vocal('vo2',148,'Gb4:h D4:e. D4:s:ts D4:e:te Eb4:e:ts',['い','わ','せ','ー','て'])
put('va',144,'Bb3:h r:e Bb3:q.:ten');put('vc',144,'Gb2:h r:e Bb2:q.:ten');put('cb',144,'Gb3:q Db3:q r:e Bb2:q.')
put('va',145,'Gb3:q Bb3:q Db4:h');put('vc',145,'Eb2:w');put('cb',145,'Eb3:q Bb2:q Eb3:q Bb3:q')
put('vc',146,'Ab2:w');put('cb',146,'Ab3:q Ab3:q Ab2:q Eb3:q')
put('cb',148,'Cb3:q Cb3:q Bb2:q Bb2:q');words('cb',148,'pizz.');words('cb',148,'marc.');dynamics('cb',148,'f')
# ---- 结束：02_extend_148.py ----

# ---- 原录入段：02_extend_153.py ----
"""PDF47: measures 149–153; recurrent string phrases checked against the page."""
SYSTEMS.add(149)
for p,a,b,c,d in [('ob','Eb5','Gb5','F5','Db5'),('bs','Eb4','Gb4','F4','Db4')]:
    last='Bb4' if p=='ob' else 'Bb3';put(p,150,f'{a}:q {b}:q {c}:e.:ss {d}:s:st:se r:e {last}:e:ts');dynamics(p,150,'f')
    put(p,151,f'{last}:h:te r:h');wedge(p,151,'diminuendo');wedge(p,151,'stop',8)
for p,ns in [('fl','Eb6 Db6 Eb6 F6 Gb6 Ab6'),('cl','F5 Eb5 F5 G5 Ab5 Bb5')]:
    a,b,c,d,e,f=ns.split();put(p,151,f'r:h r:e {a}:s:ss {b}:s:se {c}:s:ss {d}:s {e}:s {f}:s:se');dynamics(p,151,'f',10)
for p in ('pic','fl'):put(p,153,'Gb5:q:ten Ab5:q:ten Bb5:e.:ten Bb5:s:st r:s Db6:e.:ten');dynamics(p,153,'f')
put('cl',153,'Ab4+Ab5:q:ten Bb4+Bb5:q:ten C5+C6:e.:ten C5+C6:s:st r:s Eb5+Eb6:e.:ten')
put('bs',153,'Eb2+Eb3:q:ten F2+F3:q:ten Gb2+Gb3:e.:ten Gb2+Gb3:s:st r:s Bb2+Bb3:s:st Bb2+Bb3:s:st r:s')
for p in ('hn12','hn34'):
    put(p,150,'F4:q:ts:ss F4:s:te G4:s Ab4:s Bb4:s:se A4:e.:ss Bb4:t Cb5:t C5:q:se');dynamics(p,150,'f');words(p,150,'a2')
    put(p,151,'Bb4+Db5:q:acc Cb5+Eb5:q:acc Db5+F5:q:acc r:q')
    put(p,153,'Bb4+Db5:q:ten Cb5+Eb5:q:ten Db5+F5:e.:ten Db5+F5:s:st r:s Cb5+F5:s:st Cb5+F5:s:st r:s')
for p,n in [('tr1','E5'),('tr23','C5'),('tb','F3+Bb3')]:put(p,149,f'r:h r:q r:s {n}:s:st {n}:s:st r:s')
for p,ns in [('tr1',['Bb4','C5','Eb5','E5']),('tr23',['F4','Ab4','C5','C5']),('tb',['Eb3+Ab3','Gb3+Bb3','Bb3+Db4','Bb3+D4']),('bt',['Ab2','Bb2','Db3','D3'])]:
    a,b,c,d=ns;put(p,151,f'r:e {a}:s:ss {b}:s:se {c}:s {c}:s {b}:s r:s {c}:s:st r:s {b}:s:ss {c}:s:se r:s {d}:s:st r:s {d}:s:st')
dynamics('bt',151,'f',2)
for p,a,b in [('tr1','F5','E5'),('tr23','C5','C5'),('tb','Bb3+Eb4','Bb3+D4'),('bt','Bb3','Bb3')]:
    es=seq(f'r:q {a}:e:acc r:e r:q {b}:e:acc r:e')
    for ev in es:
        if ev.get('art'):ev['articulations'].append('falloff')
    put(p,152,es)
for p,a,b,c,d in [('tr1','Ab4','Bb4','C5','E5'),('tr23','F4','G4','Ab4','C5'),('tb','Gb3+Bb3','Ab3+Cb4','Gb3+Db4','Bb3+D4'),('bt','Eb3','F3','Gb3','Bb3')]:
    put(p,153,f'{a}:q:ten {b}:q:ten {c}:e.:ten {c}:s:st r:s {d}:s:st {d}:s:st r:s')
for p in ('pf','gt'):
    for m in (149,151,153):
        put(p,m,'slash:q slash:q slash:e. slash:s r:s slash:e.')
        for off,c in [(0,'Ebm7'),(4,'Fdim7'),(8,'Gbmaj7'),(13,'Bb7')]:direction(p,m,'harmony',c,off)
    for m in (150,152):
        put(p,m,'slash:q slash:q slash:q slash:q' if p=='pf' else 'slash:h slash:h');direction(p,m,'harmony','Cbmaj7');direction(p,m,'harmony','Bb7',8)
for m in range(149,154):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s2_vocal('vo1',149,'Gb4:q:te r:q r:h',['ー'])
s2_vocal('vo2',149,'Eb4:q:te r:e Eb4:s F4:s Gb4:e F4:s Eb4:s:ts Eb4:s:te D4:e.',['ー','さ','い','しょ','で','さい','ー','ご'])
s2_vocal('vo2',150,'Eb4:e D4:e Eb4:e Gb4:e Ab4:e. Gb4:s:ts Gb4:e:te Db4:e:ts',['わ','が','ま','ま','ハ','イ','ー','ウェ'])
s2_vocal('vo2',151,'Db4:h.:te r:q',['ーイ'])
s2_vocal('vo1',151,'r:q Bb4:q Ab4:e. Bb4:s:ts Bb4:s:te Bb4:e.',['H','igh','wa','-','y'])
s2_vocal('vo1',152,'Bb4:q Bb4:q Cb5:e. Db5:s:ts Db5:e:te Bb4:e:ts',['night','こ','れ','い','ー','じょう'])
s2_vocal('vo2',152,'Eb4:q Gb4:q Ab4:e. Gb4:s:ts Gb4:e:te Gb4:e:ts',['night','こ','れ','い','ー','じょう'])
s2_vocal('vo1',153,'Bb4:q:te r:e F4:s F4:s Gb4:e Ab4:s Bb4:s:ts Bb4:s:te Ab4:e.',['ー','ま','っ','つ','も','り','ー','は'])
s2_vocal('vo2',153,'Gb4:q:te r:q r:h',['ー'])
for p in ('v1','v2','va','vc','cb'):
    for m,src in [(149,121),(150,122),(151,123),(152,124),(153,125)]:
        put(p,m,[e for e in data[p][src][1] if 'direction' not in e])
for p in ('v1','v2'):
    notes=[e for e in data[p][153][1] if e.get('pitch')!='r' and 'pitch' in e]
    notes[2]['slur_start']=True;notes[3]['slur_stop']=True
# ---- 结束：02_extend_153.py ----

# ---- 原录入段：02_extend_158.py ----
"""PDF48: measures 154–158."""
SYSTEMS.add(154)
for p,ns in [('fl','Eb5 F5 Gb5'),('cl','F4 G4 Ab4')]:
    a,b,c=ns.split();put(p,155,f'r:h r:q r:s {a}:s:ss {b}:s {c}:s:se')
for p,n in [('fl','Ab5'),('cl','Bb4')]:put(p,156,f'{n}:s:acc:st {n}:s:acc:st r:s {n}:s:acc:st r:q r:h')
for p,a,b in [('ob','Ab4','F4'),('bs','Ab3','F3')]:put(p,156,f'r:q r:s {a}:s:acc:st {a}:s:acc:st r:s {a}:e:acc:st r:e {b}:s:acc:st {b}:s:acc:st r:e')
words('ob',156,'1.',5)
for p,a,b,c,d in [('pic','Bb5','Gb5','Ab5','Db6'),('fl','Bb5','Gb5','Ab5','Db6'),('cl','C5','Ab4','Bb4','Eb5')]:
    put(p,157,f'r:q {a}:e:ss {b}:e:se {c}:q:ten {d}:q:ten');dynamics(p,157,'f',4)
for p,a,b,c in [('pic','Gb5','Bb5','Cb6'),('fl','Gb5','Bb5','Cb6'),('cl','Ab4','C5','Db5')]:
    put(p,158,f'{a}:q r:q r:q {b}:e:st {b}:s:ss {c}:s:se');wedge(p,158,'diminuendo');wedge(p,158,'stop',4)
for p in ('hn12','hn34'):
    es=seq('r:q F4:q:acc F5:h:acc');es[1]['gliss_start']=True;es[2]['gliss_stop']=True;put(p,154,es);words(p,154,'a2',4)
    put(p,155,'Eb5:h:ss Bb4:h:se')
for p,a,b,c in [('tr1','F5','F5','Eb5'),('tr23','C5','D5','C5'),('tb','Eb3+Eb4','Eb3+Eb4','Db3+Db4'),('bt','Bb3','C4','Bb3')]:
    put(p,154,f'r:q {a}:e:st r:e {b}:s {b}:s {c}:s:ss {b}:s:se r:q')
for p,n in [('tr1','Db5'),('tr23','Bb4'),('tb','F3+Cb4'),('bt','Ab3')]:put(p,155,f'{n}:e:st {n}:e:st r:e {n}:s:st {n}:s:st r:h')
def s2_156(a,b):return f'{a}:s:acc:st {a}:s:acc:st r:s {a}:s:acc:st r:s {b}:s:acc:st {b}:s:acc:st r:s {b}:e:acc:st r:e {b}:s:acc:st {b}:s:acc:st r:e'
for p,a,b in [('hn12','Bb4+F5','A4+F5'),('hn34','F4+Bb4','F4+Bb4'),('tr1','F5','E5'),('tr23','C5','C5'),('tb','Bb3+Eb4','Bb3+D4'),('bt','Bb3','Bb3'),('v1','Eb6','D6'),('v2','Eb5','D5'),('va','F4','F4'),('vc','Bb2','Bb2')]:put(p,156,s2_156(a,b))
# The contrabass has the shorter middle attack printed in this bar.
put('cb',156,s2_short_hits('Bb2','Bb2'));words('cb',156,'arco')
for p,a,b in [('tr1','F5','G5'),('tr23','C5','Eb5'),('tb','Bb3+Eb4','Ab3+D4'),('bt','Bb3','F3')]:
    es=seq(f'r:q {a}:e:acc r:e r:q {b}:e:acc r:e')
    for ev in es:
        if ev.get('art'):ev['articulations'].append('falloff')
    put(p,157,es);dynamics(p,157,'f',4)
for p in ('bd','cy'):put(p,157,'r:q u:q:ls r:h');dynamics(p,157,'f',4)
for p,ns in [('ob','Eb5 Db5 D5 Eb5 Gb5 Ab5 Ab5'),('bs','Eb3 Db3 D3 Eb3 Gb3 Ab3 Ab3'),('tr1','F5 Eb5 E5 F5 Ab5 Bb5 Bb5'),('tr23','C5 C5 Db5 Db5 Eb5 Eb5 E5'),('tb','Eb3 Db3 D3 Eb3 Gb3 Ab3 Ab3'),('bt','Bb3 Bb3 Cb4 Cb4 Db4 Db4 D4'),('v1','Eb5 Db5 D5 Eb5 Gb5 Ab5 Ab5'),('v2','Eb4 Db4 D4 Eb4 Gb4 Ab4 Ab4'),('va','Ab3 Ab3 Gb3 Ab3 Db4 Cb4 C4')]:
    a,b,c,d,e,f,g=ns.split();put(p,158,f'{a}:e:acc:st {b}:e:st {c}:e:st {d}:e:st {e}:e.:acc:ten {f}:s:st r:s {g}:e.:acc:st'+(':ts' if p in ('tr1','tr23','tb','bt') else ''))
words('tb',158,'a2')
for p in ('pf','gt'):
    for m,c in [(154,'Abm7'),(155,'Fm7b5')]:
        put(p,m,'slash:q slash:q slash:q slash:q' if p=='pf' else [{'forward':True,'dur':Fraction(16)}]);direction(p,m,'harmony',c)
    put(p,156,s2_hits('slash','slash'));direction(p,156,'harmony','Bb7sus4');direction(p,156,'harmony','Bb7',5)
    put(p,157,'r:q slash:q slash:q slash:q' if p=='pf' else 'r:q slash:q:acc slash:h:acc');direction(p,157,'harmony','Cbmaj7',4);direction(p,157,'harmony','Bb7',8)
    put(p,158,'slash:q slash:q slash:e. slash:s r:s slash:e.')
    for off,c in [(0,'Ebm7'),(4,'Fdim7'),(8,'Gbmaj7'),(13,'Bb7')]:direction(p,158,'harmony',c,off)
for m in range(154,159):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s2_vocal('vo1',154,'r:h r:q Cb5:q',['い']);s2_vocal('vo2',154,'Gb4:q. F4:s Gb4:s Gb4:h',['な','い','よ','ー'])
s2_vocal('vo1',155,'Ab4:s Gb4:s F4:e:ts F4:h:te r:q',['じ','わ','る','ー']);s2_vocal('vo2',155,'r:h r:q r:s Eb4:s F4:s Gb4:s',['だ','か','ら'])
s2_vocal('vo1',156,'r:q r:s Ab4:s Ab4:s r:s Ab4:s r:s r:e Ab4:s Ab4:s r:e',['right','ー','way','to','night'])
s2_vocal('vo2',156,'Ab4:s Ab4:s r:s Ab4:s r:q r:q Ab4:s Ab4:s r:e',['right','ー','way','to','night'])
for p in ('v1','v2','va','vc','cb'):
    put(p,154,[e for e in data[p][126][1] if 'direction' not in e]);put(p,155,[e for e in data[p][127][1] if 'direction' not in e])
put('va',155,'Cb4:h.:acc r:s C4:s:ss D4:s Eb4:s:se')
for p,a,b,c,d in [('v1','Bb5','Gb5','Ab5','Db6'),('v2','Bb4','Gb4','Ab4','Db5'),('va','Gb4','Db4','Eb4','F4')]:
    put(p,157,f'r:q {a}:e:ten {b}:e:ten {c}:q:ten {d}:q:ten');dynamics(p,157,'f',4)
put('vc',157,'r:q Cb3:q Bb2:h');put('cb',157,'r:q Cb3:q Bb2:q Bb2:q');words('cb',157,'pizz.');words('cb',157,'marc.')
for p in ('vc','cb'):dynamics(p,157,'f',4)
put('vc',158,'Eb2:q:ten F2:q:ten Gb2:e.:acc Gb2:s:st r:s Bb2:e.:acc');put('cb',158,'Eb3:q F3:q Gb3:q r:s Bb2:e.')
# ---- 结束：02_extend_158.py ----

# ---- 原录入段：02_extend_164.py ----
"""PDF49: measures 159–164."""
SYSTEMS.add(159)
for p,n in [('pic','Db6'),('fl','Db6'),('cl','Eb5')]:put(p,159,n+':e:st r:e r:q r:h')
for p,o in [('fl',6),('bs',3)]:
    put(p,161,f'Eb{o}:e:acc:st Db{o}:e:st D{o}:e:st Eb{o}:e:st Gb{o}:e.:acc:ss Ab{o}:s:st:se r:e Ab{o}:e:acc:ten')
    put(p,162,f'r:h Ab{o}:e:acc:ss Gb{o}:e:st:se Eb{o}:e:acc:ss Db{o}:e:st:se');put(p,163,f'Eb{o}:q r:q r:h')
for p,n,run in [('ob','Gb4','Gb4 F4 Gb4 Ab4 Bb4 Ab4 Eb4 Db4'),('cl','F4','F4 Eb4 F4 G4 Ab4 G4 C4 C4')]:
    put(p,161,f'r:h r:q r:e {n}:e:acc:ts')
    a,b,c,d,e,f,g,h=run.split();put(p,162,f'{a}:e:te {b}:e:st {c}:e:st {d}:e:st {e}:e:acc:ss {f}:e:st:se {g}:e:acc:ss {h}:e:st:se')
    put(p,163,('Eb4' if p=='ob' else 'C4')+':q r:q r:h')
for p,ns in [('pic','Ab5 Bb5 Cb6 Db6'),('fl','Ab5 Bb5 Cb6 Db6'),('ob','Ab4 Bb4 Cb5 Db5'),('cl','Bb4 C5 Db5 Eb5')]:
    nn=ns.split();put(p,164,'r:h r:q '+nn[0]+':s:ss '+' '.join(n+':s' for n in nn[1:]))
for p,a,b in [('tr1','Bb5','Eb5'),('tr23','E5','C5'),('tb','Ab3','Cb3+Gb3'),('bt','D4','Bb3')]:
    es=seq(f'{a}:e:te r:e r:e {b}:s:st {b}:s:st r:h');es[0]['art']='falloff';es[0]['articulations']=['falloff'];put(p,159,es)
for p,a,b,c,d in [('tr1','Ab4','Bb4','C5','E5'),('tr23','Ab4','G4','Ab4','C5'),('tb','Gb3+Bb3','Ab3+Cb4','Bb3+Db4','Bb3+D4'),('bt','Eb3','F3','Gb3','F3')]:
    put(p,160,f'{a}:q:ten {b}:q:ten {c}:e.:ten {c}:s:st r:s {d}:s:st {d}:s:st r:s')
for p,ns in [('tr1','F5 Eb5 E5 F5 Ab5 Bb5 Bb5'),('tr23','C5 C5 Db5 Db5 Eb5 Eb5 E5'),('tb','Eb3 Db3 D3 Eb3 Gb3 Ab3 Ab3'),('bt','Eb3 Db3 D3 Eb3 Gb3 Ab3 Ab3')]:
    a,b,c,d,e,f,g=ns.split();put(p,161,f'{a}:e:acc:st {b}:e:st {c}:e:st {d}:e:st {e}:e.:acc:ss {f}:s:st:se r:e {g}:e:acc:ts')
for p,ns in [('tr1','Bb5 Bb5 Ab5 F5 Eb5'),('tr23','E5 Eb5 Db5 C5 Bb4'),('tb','Ab3 Ab3 Gb3 Eb3 Db3'),('bt','Ab3 Ab3 Gb3 Eb3 Db3')]:
    a,b,c,d,e=ns.split();es=seq(f'{a}:e:te r:e r:q {b}:e:acc:ss {c}:e:st:se {d}:e:acc:ss {e}:e:st:se');es[0]['art']='falloff';es[0]['articulations']=['falloff'];put(p,162,es)
for p in ('tb','bt'):words(p,161,'a2')
for p,a,b in [('tr1','F5','E5'),('tr23','C5','Bb4'),('tb','Gb3+Bb3','F3+Ab3'),('bt','Eb3','D3')]:
    put(p,163,f'{a}:h {b}:h');put(p,164,f'{a}:h {a}:e:st r:s {a}:s:acc:ts {a}:q:te')
put('ti',164,'r:h Eb3:h:tr');dynamics('ti',164,'mf',8);wedge('ti',164,'crescendo',8);wedge('ti',164,'stop',16)
for p in ('pf','gt'):
    for m in (159,161,163):
        put(p,m,'slash:q slash:q slash:q slash:q' if p=='pf' else 'slash:h slash:h');direction(p,m,'harmony','Cbmaj7');direction(p,m,'harmony','Bb7',8)
    for m in (160,162):
        put(p,m,'slash:q slash:q slash:e. slash:s r:s slash:e.')
        for off,c in [(0,'Ebm7'),(4,'Fdim7'),(8,'Gbmaj7'),(13,'Bb7')]:direction(p,m,'harmony',c,off)
    put(p,164,'slash:q slash:q slash:q slash:q' if p=='pf' else [{'forward':True,'dur':Fraction(16)}]);direction(p,164,'harmony','Ebm9')
for m in range(159,165):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s2_vocal('vo1',161,'r:h r:q r:e Gb4:e:ts',['ま']);s2_vocal('vo2',161,'r:h r:q r:e Eb4:e:ts',['ま'])
s2_vocal('vo1',162,'Gb4:e:te F4:e Gb4:e Ab4:e Bb4:e Ab4:e Eb4:e Db4:e',['ー','る','で','な','が','れ','ぼ','し'])
s2_vocal('vo2',162,'Eb4:e:te Db4:e Eb4:e F4:e Gb4:e F4:e Bb3:e Bb3:e',['ー','る','で','な','が','れ','ぼ','し'])
s2_vocal('vo1',163,'Eb4:q:ts Eb4:s:te Eb4:s Gb4:s Bb4:s Ab4:q F4:e Eb4:s Eb4:s:ts',['の','ー','よ','う','な','ふ','た','り','だ'])
s2_vocal('vo2',163,'Cb4:q:ts Cb4:s:te Cb4:s Eb4:s Gb4:s F4:q D4:e D4:s D4:s:ts',['の','ー','よ','う','な','ふ','た','り','だ'])
s2_vocal('vo1',164,'Eb4:e:te F4:s F4:s:ts F4:q:te Ab4:e. Gb4:s:ts Gb4:e:te F4:s F4:s',['ー','ね','と','ー','ま','ぶ','ー','し','く'])
s2_vocal('vo2',164,'D4:e:te Eb4:s Eb4:s:ts Eb4:q:te Gb4:e. F4:s:ts F4:e:te Cb4:s Cb4:s',['ー','ね','と','ー','ま','ぶ','ー','し','く'])
put('v1',159,'Bb5:h Ab5:h');put('v2',159,'Bb4:h Ab4:h');put('va',159,'Eb4:h D4:h');put('vc',159,'Cb3:q:ss Gb3:q:se Bb3:q:ss Bb2:q:se')
for p,ns in [('v1','Bb5 Bb5 Ab5 Gb5 F5 Gb5 Ab5'),('v2','Ab4 Ab4 Gb4 F4 Eb4 F4 Gb4'),('va','Db4 Db4 Cb4 Bb3 Ab3 Bb3 Cb4')]:
    a,b,c,d,e,f,g=ns.split();put(p,160,f'{a}:e:ten {b}:e:ten {c}:e:ten {d}:e:ten {e}:e:ss {f}:e {g}:q:se')
for p,ns in [('v1','Eb5 Db5 D5 Eb5 Gb5 Ab5'),('v2','Eb4 Db4 D4 Eb4 Gb4 Ab4'),('va','Bb3 Ab3 Bb3 Cb4 D4 Eb4')]:
    a,b,c,d,e,f=ns.split();put(p,161,f'{a}:e:acc:st {b}:e:st {c}:e:st {d}:e:st {e}:e.:acc:ss {f}:s:st:se r:e {f}:e:acc:ts')
for p,ns in [('v1','Ab5 Ab5 Gb5 Eb5 Db5'),('v2','Ab4 Ab4 Gb4 Eb4 Db4'),('va','Eb4 Cb4 Bb3 Ab3 Ab3')]:
    a,b,c,d,e=ns.split();es=seq(f'{a}:e:te r:e r:q {b}:e:acc:ss {c}:e:st:se {d}:e:acc:ss {e}:e:st:se');es[0]['art']='falloff';es[0]['articulations']=['falloff'];put(p,162,es)
for m in (160,162):put('vc',m,'Eb3:q:ten F3:q:ten Gb3:e.:ten Gb2:s:st r:s Bb2:e.:ten')
put('vc',161,'Cb3:q:ten Gb2:q:ten Bb2:q:ten F3:q:ten')
put('v1',163,'Eb5:q:ss Db6:q:se Cb6:q:ss Bb5:q:se');put('v2',163,'Eb4:q:ss Db5:q:se Cb5:q:ss Bb4:q:se');put('va',163,'Gb3:q:ss Eb4:q:se D4:q:ss F4:q:se');put('vc',163,'Cb4:q:ss Gb3:q:se Cb3:h')
for p,a,ns in [('v1','Gb5','Ab5 Bb5 Cb6 Db6'),('v2','Gb4','Ab4 Bb4 Cb5 Db5')]:
    nn=ns.split();put(p,164,f'{a}:h {a}:e:st r:s {a}:s '+nn[0]+':s:ss '+' '.join(n+':s' for n in nn[1:]))
put('va',164,'Eb4:h Db4:e:st r:s Db4:s:st r:e Db4:e:st');put('vc',164,'Eb2:q.:ss Bb2:e:se Eb3:h')
for m in (159,161,163):put('cb',m,'Cb3:q Cb3:q Bb2:q Bb2:q')
for m in (160,162):put('cb',m,'Eb3:q F3:q Gb3:q r:s Bb2:e.')
put('cb',164,'Eb3:q.:ss Bb2:e:se Eb3:h');words('cb',164,'arco')
# ---- 结束：02_extend_164.py ----

# ---- 原录入段：02_extend_170.py ----
"""PDF 50: measures 165–170, individually read from page crops."""
SYSTEMS.add(165);REHEARSALS[165]='Q';TEMPOS[169]=112
TRANSPOSE_CHANGES[('xy',165)]=(0,0,2);SOUND_PROGRAM_CHANGES[('xy',165)]=10
for p,n in [('pic','Eb6'),('fl','Eb6'),('ob','Eb5'),('cl','F5')]:put(p,165,n+':e:acc:st:se r:e r:q r:h')
for p,ns in [('pic','Ab5 Gb5 Eb5 Db5'),('fl','Ab5 Gb5 Eb5 Db5'),('ob','Ab5 Gb5 Eb5 Db5'),('cl','Bb5 Ab5 F5 Eb5')]:
 a,b,c,d=ns.split();put(p,166,f'r:h {a}:e:acc:ss {b}:e:st:se {c}:e:acc:ss {d}:e:st:se');dynamics(p,166,'f',8)
def riff165(p,ns,first=165,flags=True):
 a,b,c,d,e,f=ns.split();put(p,first,f'{a}:e:acc:st {b}:e:st {c}:e:st {d}:e:st {e}:e.:acc:ss {f}:s:st:se r:e {f}:e:ten:ts:ss')
def riff166(p,ns,m=166):
 a,b,c,d,e=ns.split();put(p,m,f'{a}:e:te {b}:e:st:se r:s {a}:s:acc:st r:e {a}:e:acc:ss {b}:e:st:se {c}:e:acc:ss {d}:e:st:se')
def riff168(p,ns,m=168):
 a,b,c,d=ns.split();put(p,m,f'{a}:e:te {b}:e:st:se r:s {a}:s:acc:st r:e {c}:e:acc:ss {a}:e:st:se {c}:e:acc:ss {d}:e:st:se')
for p in ('pic','fl','ob'):
 riff165(p,'Eb5 Db5 D5 Eb5 Gb5 Ab5',167);riff168(p,'Ab5 Gb5 Bb5 Cb6')
rif='F5 Eb5 E5 F5 Ab5 Bb5';riff165('cl',rif,167);riff168('cl','Bb5 Ab5 C6 Db6')
for p,ns,ns2,ns3 in [('hn12','Ab4 Gb4 G4 Ab4 Cb5 Db5','Db5 Cb5 Ab4 Gb4 Gb4','Db5 Cb5 Eb5 F5'),('hn34','Ab4 Gb4 G4 Ab4 Cb5 Db5','Db5 Cb5 Ab4 Gb4 Gb4','Db5 Cb5 Eb5 F5'),('tr1',rif,'Bb5 Ab5 F5 Eb5 Eb5','Bb5 Ab5 C6 Db6'),('v1','Eb6 Db6 D6 Eb6 Gb6 Ab6','Ab6 Gb6 Eb6 Db6 Db6','Ab6 Gb6 Bb6 Cb7'),('v2','Eb5 Db5 D5 Eb5 Gb5 Ab5','Ab5 Gb5 Eb5 Db5 Db5','Ab5 Gb5 Bb5 Cb6'),('va','Eb4 Db4 D4 Eb4 Gb4 Ab4','Ab4 Gb4 Eb4 Db4 Db4','Ab4 Gb4 Bb4 Cb5')]:
 for m in (165,167):riff165(p,ns,m)
 riff166(p,ns2);riff168(p,ns3)
 if p in ('hn12','hn34','tr1'):dynamics(p,165,'f')
# Trumpets 2 and 3 have independent rhythms, sharing a staff.
for m in (165,167):put('tr23',m,'F4:e:acc:st Eb4:e:st E4:e:st F4:e:st Ab4:e.:ten:ss Bb4:s:st:se r:e Bb4:e:ten:ts')
put('tr23',166,'Bb4:e:te Ab4:e:st r:s Bb4:s:acc:st r:e Bb4:e:ten:ss Ab4:e:st:se F4:e:ten:ss Eb4:e:st:se')
put('tr23',168,'Bb4:e:te Ab4:e:st r:s Bb4:s:acc:st r:e C5:e:ten:ss Bb4:e:st:se C5:e:ten:ss Db5:e:st:se')
for m,n in [(165,'F4'),(166,'G4'),(167,'Ab4')]:putv('tr23',m,2,f'{n}:e:st r:e r:q {n}:e:st r:s {n}:s:ts {n}:e:te {n}:e:st')
putv('tr23',168,2,'Ab4:q:ten G4:q:ten G4:e.:ten G4:s:st r:s G4:e.:ten');dynamics('tr23',165,'f')
for p,ns,tail in [('bs',['Cb2+Cb3','Bb1+Bb2','Eb2+Eb3'],'Eb2+Eb3:q:ten F2+F3:q:ten Gb2+Gb3:e.:ten Gb2+Gb3:s:st r:s Bb2+Bb3:e.:ten'),('tb',['Cb3+Bb3','Bb2+Bb3','Eb3+Bb3'],'Eb3+Bb3:q:ten F3+D4:q:ten Gb3+Bb3:e.:ten Gb3+Bb3:s:st r:s Bb3:e.:ten'),('bt',['Cb2','Bb1','Eb2'],'Eb2:q:ten F2:q:ten Gb2:e.:ten Gb2:s:st r:s Bb2:e.:ten'),('tu',['Cb2','Bb1','Eb2'],'Eb2:q:ten F2:q:ten Gb2:e.:ten Gb2:s:st r:s Bb2:e.:ten'),('cb',['Cb3','Bb2','Eb3'],'Eb3:q:ten F3:q:ten Gb3:e.:ten Gb3:s:st r:s Bb3:e.:ten')]:
 for m,n in zip(range(165,168),ns):put(p,m,f'{n}:e:st r:e r:q {n}:e:st r:s {n}:s:ts {n}:e:te {n}:e:st')
 put(p,168,tail)
 if p!='cb':dynamics(p,165,'f')
words('tb',168,'a2',13)
for p,n1,n2 in [('pic','Eb6',None),('fl','Eb6','Gb6'),('ob','Cb5+Eb5','Cb5'),('cl','F5+Ab5','Ab5'),('bs','Ab2+Ab3','Db3'),('hn12','Db5','Eb5'),('hn34','F4+Ab4','F4+Ab4'),('tr1','F5','Ab5'),('tr23','Bb4+Db5','Db5+F5'),('tb','Ab3+Eb4','Db4'),('bt','Ab2','Db3'),('tu','Ab2','Db2'),('v1','Eb6','Gb6'),('v2','Gb5','Ab5'),('va','Cb5','Cb5'),('vc','Ab3','Db4'),('cb','Ab3','Db3')]:
 for m,n in [(169,n1),(170,n2)]:
  if n:put(p,m,n+':w');dynamics(p,m,'mf');wedge(p,m,'crescendo');wedge(p,m,'stop',16)
words('tb',170,'a2')
put('ti',165,'Eb3:q:acc r:q r:h');dynamics('ti',165,'f')
for m,dyn in [(165,'f'),(169,'mf')]:
 put('bd',m,'u:q:ls r:q r:h');put('cy',m,'u:w:ls');dynamics('bd',m,dyn);dynamics('cy',m,dyn)
put('bd',170,'u:w:tr');dynamics('bd',170,'mp');wedge('bd',170,'crescendo');wedge('bd',170,'stop',16);dynamics('bd',170,'mf',16);put('cy',170,'u:w:ls')
for m in (165,167):put('xy',m,'Eb4:e Db4:e D4:e Eb4:e Gb4:e. Ab4:s r:e Ab4:e:ts')
put('xy',166,'Ab4:e:te Gb4:e r:s Ab4:s r:e Ab4:e Gb4:e Eb4:e Db4:e')
put('xy',168,'Ab4:e:te Gb4:e r:s Ab4:s r:e Bb4:e Ab4:e Bb4:e Cb5:e');words('xy',165,'Glock.');dynamics('xy',165,'f')
for p in ('pf','gt'):
 for m,ch in [(165,'Cbmaj7'),(166,'Bb7'),(167,'Ebm7'),(169,'Abm7'),(170,'Abm7/Db')]:
  put(p,m,'slash:q slash:q slash:q slash:q' if p=='pf' else (join(seq('slash:h'),[{'forward':True,'dur':Fraction(8)}]) if m>=169 else [{'forward':True,'dur':Fraction(16)}]));direction(p,m,'harmony',ch)
 put(p,168,'slash:q slash:q slash:q slash:q' if p=='pf' else 'slash:q slash:q slash:e. slash:s r:s slash:e.')
 for off,ch in [(0,'Ebm7'),(4,'Fdim7'),(8,'Gbmaj7'),(13,'Bb7')]:direction(p,168,'harmony',ch,off)
for m in range(165,171):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
for p,ns in [('vo1',['Gb4','Db4','Bb4','Cb5']),('vo2',['Db4','Bb3','Db4','Eb4'])]:
 a,b,c,d=ns;s2_vocal(p,165,a+':w:ts',['て']);s2_vocal(p,166,f'{a}:q:te r:e {b}:e {c}:e. {d}:s:ts {d}:e:te {c}:e',['ー','ま','ぶ','し','ー','く']);s2_vocal(p,167,a+':w',['て'])
put('vc',165,'Cb3:h.:ss Gb3:q:se');put('vc',166,'Bb2:w');put('vc',167,'Eb2:w');put('vc',168,'Eb2:q:ten F2:q:ten Gb2:e.:ten Gb2:s:st r:s Bb2:e.:ten')
# ---- 结束：02_extend_170.py ----

# ---- 原录入段：02_extend_184.py ----
"""PDF51: 171–184; omitted orchestral staves are tacet."""
TIME_CHANGES[171]=(3,4);TIME_CHANGES[172]=(4,4)
SYSTEMS.update({171,178});REHEARSALS.update({172:'R',178:'S'});TEMPOS.update({171:109,175:97,178:111})
for p in ('hp','v1'):words(p,172,'rit.')
for m,flag in [(172,''),(173,':ts'),(174,':te'),(175,':ts'),(176,':te:ts'),(177,':te')]:
 put('pf',m,'slash:w'+flag);put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
for m,ch in [(172,'Cbmaj7'),(173,'Bb7sus4'),(175,'Bb7')]:direction('pf',m,'harmony',ch)
for p,n in [('v1','Cb6'),('v2','Eb5'),('va','Gb4'),('vc','Cb3'),('cb','Cb3')]:put(p,172,n+':w');dynamics(p,172,'mp')
put('v1',173,'Bb5:q:ss Ab5:q Gb5:q F5:q:se');put('v2',173,'Eb5:h Eb5:q:ss D5:q:se');put('va',173,'F4:q:ss Gb4:q Ab4:h:se')
for p in ('vc','cb'):put(p,173,'Bb2:w')
for p,n,n2 in [('v1','Eb5','D5'),('v2','Bb4','Bb4'),('va','F4','F4'),('vc','Bb2','Bb2'),('cb','Bb2','Bb2')]:
 put(p,174,n+':w');wedge(p,174,'diminuendo')
 for m,flags in [(175,':ts'),(176,':te:ts'),(177,':te')]:put(p,m,n2+':w:tr'+flags)
 wedge(p,177,'stop',16)
# Free glissando lines have no printed end notes in 174–177.
# Store only written attacks; preserve unspecified glissandi as directions.
es=seq('F7:t Eb7:t D7:t Cb7:t Bb6:t Ab6:t Gb6:t');put('hp',174,es+[{'forward':True,'dur':Fraction(25,2)}]);words('hp',174,'gliss. ↓',Fraction(7,2))
for m in (174,175,176,177):
 if m!=174:put('hp',m,[{'forward':True,'dur':Fraction(16)}])
 put('hp',m,[{'forward':True,'dur':Fraction(16)}],2)
words('hp',175,'gliss. ↓');put('hp',176,'Bb2:w',2);words('hp',176,'gliss. ↑',0,2);words('hp',177,'gliss. ↑')
chord='Db4+Eb4+Gb4+Ab4'
for m in (178,180,182,184):put('pf',m,f'{chord}:q:ss Gb4:q Db4:q Eb4:q'+(':se' if m==184 else ''))
for m in (179,181,183):put('pf',m,'Bb4:q Db4:q '+('Db5' if m==183 else 'Gb4')+':q Db4:q:se')
for m,ch in [(178,'Cb6add9'),(180,'Bbm11'),(182,'Cb6add9'),(184,'Ebm11')]:direction('pf',m,'harmony',ch)
for a,n in [(178,'Cb3+Gb3'),(180,'Bb2+Bb3'),(182,'Cb3+Gb3')]:put('pf',a,n+':w:ts',2);put('pf',a+1,n+':w:te',2)
put('pf',184,'Eb3+Bb3:w',2);dynamics('pf',178,'mp')
for m,flag in [(182,':ts'),(183,':te:ts'),(184,':te')]:put('v1',m,'Bb5:w'+flag)
dynamics('v1',182,'p');wedge('v1',182,'crescendo');wedge('v1',184,'stop',16)
put('v2',183,'r:h Gb5:q:ss F5:q');put('v2',184,'Eb5:w:se');dynamics('v2',183,'p',8);wedge('v2',183,'crescendo',8);wedge('v2',184,'stop',16)
put('va',184,'Db4:q:ss Eb4:q F4:q Eb4:q:se');dynamics('va',184,'p');wedge('va',184,'crescendo');wedge('va',184,'stop',16)
put('vc',184,'r:h Eb3:h');dynamics('vc',184,'p',8);wedge('vc',184,'crescendo',8);wedge('vc',184,'stop',16)
put('hp',184,seq('Db3:t Eb3:t F3:t Gb3:t Ab3:t Bb3:t Cb4:t')+[{'forward':True,'dur':Fraction(25,2)}],2);words('hp',184,'gliss. ↑',Fraction(7,2),2)
# ---- 结束：02_extend_184.py ----

# ---- 原录入段：02_extend_191.py ----
"""PDF52: 185–191."""
SYSTEMS.add(185)
put('fl',188,'Db5:q:ss Eb5:q F5:q Gb5:q:se');dynamics('fl',188,'mp')
for m,n in [(189,'Ab5'),(190,'Bb5'),(191,'Gb5')]:put('fl',m,n+':w')
put('cl',190,'Bb4+Db5:w');dynamics('cl',190,'mp');put('cl',191,'Ab4+C5:w:ts')
put('bs',189,'r:q Gb3:q:ss Gb4:q F4:q:se');dynamics('bs',189,'mp',4);words('bs',189,'1.',4)
for m in (190,191):put('bs',m,'Db4:h.:ss Cb4:e Bb3:e:se')
for p,ns in [('hn12',['Db4+Eb4','Eb4+Ab4','Db4+Eb4']),('hn34',['Gb3+Bb3','F3+Bb3','Gb3+Bb3'])]:
 for a,n in zip((186,188,190),ns):
  put(p,a,n+':w:ts');put(p,a+1,n+':w:te');wedge(p,a,'crescendo');wedge(p,a if a==186 else a+1,'stop',16)
  if a in (186,190):dynamics(p,a,'mp')
for p,n in [('tb','Bb3+Eb4'),('bt','Gb3'),('tu','Cb3')]:
 put(p,190,n+':w:ts');put(p,191,n+':w:te');dynamics(p,190,'mp');wedge(p,190,'crescendo');wedge(p,191,'stop',16)
for m in (186,188,190):put('xy',m,'Ab4:q Gb4:q Db4:q Eb4:q')
for m in (187,189,191):put('xy',m,'Bb4:q Db4:q '+('Db5' if m==191 else 'Gb4')+':q Db4:q')
dynamics('xy',186,'mp')
put('pf',185,'F4:q:ss Db4:q Eb4:h:se');put('pf',185,'Db3+Gb3:w',2);direction('pf',185,'harmony','Gbmaj7/Db')
for m in range(186,192):
 for st in (1,2):put('pf',m,copy.deepcopy(data['pf'][m-8][st]),st)
# Directions are attached to the copied lane as part of the source events.
for m in range(186,192):put('gt',m,[{'forward':True,'dur':Fraction(16)}])
for m,ch in [(186,'Cb6add9'),(188,'Bbm11'),(190,'Cb6add9')]:direction('gt',m,'harmony',ch)
# Piano mp is already included in the copied m178 right-hand lane.
for p,n in [('v1','Db5'),('v2','F4'),('va','Bb3'),('vc','Db3'),('cb','Db3')]:put(p,185,n+':w');dynamics(p,185,'mp')
put('v1',186,'Bb4:w');put('v1',187,'Db5:w');put('v1',188,'Db5:q:ss Eb5:q F5:q Gb5:q:se')
for m,n in [(189,'Ab5'),(190,'Bb5'),(191,'Gb5')]:put('v1',m,n+':w')
put('v2',186,'Gb4:w:ts');put('v2',187,'Gb4:w:te');put('v2',188,'Gb4:q:ss Gb4:q Ab4:q Bb4:q:se');put('v2',189,'Db5:w');put('v2',190,'Cb5:w');put('v2',191,'Bb4:w:ts')
put('va',186,'Eb4:w:ts');put('va',187,'Eb4:h:te Db4:q:ss Cb4:q:se');put('va',188,'Db4:w');put('va',189,'Gb4:w');put('va',190,'Eb4:w:ts');put('va',191,'Eb4:w:te')
for p in ('vc','cb'):
 for a,n in [(186,'Cb3'),(188,'Bb2'),(190,'Cb3')]:put(p,a,n+':w:ts');put(p,a+1,n+':w:te')
# ---- 结束：02_extend_191.py ----

# ---- 原录入段：02_extend_198.py ----
"""PDF53: measures 192–198."""
SYSTEMS.add(192);REHEARSALS[195]='T';TEMPOS[195]=104;words('pic',195,'Swing eighths (2:1)');words('v1',195,'Swing eighths (2:1)')
put('fl',192,'Ab5:h Gb5:h');put('fl',193,'F5:w');put('fl',194,'Db6:w')
put('ob',192,'Bb4+Eb5:h Bb4+Db5:h');put('ob',193,'Db5+Gb5:w');put('ob',194,'Eb5+Gb5:w')
put('cl',192,'Ab4+C5:h:te C5+Eb5:h');put('cl',193,'Ab4+C5:w');put('cl',194,'Ab4+C5:w')
for m,n in [(192,'Eb4'),(193,'Db4'),(194,'Cb4')]:put('bs',m,n+':w')
for p,ns in [('hn12',['F4+Ab4','Ab4+Cb5','F4+Bb4']),('hn34',['Bb3+Db4','Ab3+F4','Gb3+Db4']),('tb',['Bb3+Db4','Gb3+Bb3','Gb3+Bb3']),('bt',['Gb3','F3','Eb3']),('tu',['Eb2','Db2','Cb2'])]:
 for m,n in zip(range(192,195),ns):put(p,m,n+':w')
for p in ('fl','ob','cl','bs','hn12','hn34','tb','bt','tu'):
 wedge(p,192,'crescendo');wedge(p,193,'stop',16);dynamics(p,194,'mf');wedge(p,194,'crescendo');wedge(p,194,'stop',16)
 if p in ('ob','hn12','hn34','tb','bt','tu'):dynamics(p,192,'mp')
put('fl',196,seq('r:h r:q')+tri('Eb5:e:ss F5:e Gb5:e:se'));dynamics('fl',196,'mf',12);words('fl',196,'1.',12)
put('fl',197,'Ab5:e:ss Gb5:e Ab5:e Bb5:e:ts Bb5:q:te Cb6:q');put('fl',198,'Ab5:w:se')
for p,n195,n197,n198 in [('tb','Gb3+Db4','Cb4+F4','Db4+F4'),('bt','Eb3','Gb3','F3')]:
 put(p,195,f'r:h r:e {n195}:q.:acc');dynamics(p,195,'mf',10);wedge(p,195,'crescendo',10);wedge(p,195,'stop',16)
 put(p,197,f'r:q {n197}:e:st r:e r:e {n197}:q.:ten');dynamics(p,197,'mf')
 put(p,198,f'{n198}:e:ten {n198}:e:st r:q r:e {n198}:q.:ten')
put('xy',192,'Ab4:q Gb4:q Db4:q Eb4:q');put('xy',193,'F4:q Db4:q Eb4:h')
put('pf',192,'Db4+Eb4+Gb4+Ab4:q:ss Gb4:q Db4:q Eb4:q:se');put('pf',192,'Eb3+Bb3:w',2)
put('pf',193,'F4:q:ss Db4:q Eb4:h:se');put('pf',193,'Db3+Gb3:w',2)
put('pf',194,'Eb3+Ab3+Db4:w');put('pf',194,'Cb3+Gb3:w',2)
for p in ('pf','gt'):
 for m,ch in [(192,'Ebm11'),(193,'Gbmaj7/Db'),(194,'Cbmaj13')]:
  if p=='gt':put(p,m,[{'forward':True,'dur':Fraction(16)}])
  direction(p,m,'harmony',ch)
 for m in range(195,199):put(p,m,'slash:q slash:q slash:q slash:q')
 for m,ch in [(195,'Ebm9'),(197,'Abm6'),(198,'Db6add9')]:direction(p,m,'harmony',ch)
words('pf',195,'Backing')
for m in range(195,199):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('v1',192,'Ab5:h:ss Gb5:h:se');put('v1',193,'F5:w');put('v1',194,'Db5:w:tr')
put('v2',192,'Bb4:h:te Db5:h');put('v2',193,'Gb4+Bb4:w');words('v2',193,'div.');put('v2',194,'Bb4:w:tr');words('v2',194,'unis.')
put('va',192,'Db4:w');put('va',193,'Gb4:w');put('va',194,'Eb4:w:tr')
for p in ('vc','cb'):
 put(p,192,'Eb3:w');put(p,193,'Db3:w');es=seq('Cb3:h:ss Bb3:h:se');es[0]['gliss_start']=True;es[1]['gliss_stop']=True;put(p,194,es)
for p in ('v1','v2','va','vc','cb'):
 wedge(p,192,'crescendo');wedge(p,193,'stop',16);wedge(p,194,'crescendo');wedge(p,194,'stop',16)
 if p in ('v1','v2','va'):dynamics(p,194,'mf')
for p,ns in [('v1','D5:e:ten:ss Eb5:e:ten E5:e:ten:se'),('v2','D4:e:ten:ss Eb4:e:ten E4:e:ten:se'),('va','C3:e:ten:ss Db3:e:ten D3:e:ten:se')]:
 put(p,195,seq('r:h r:q')+tri(ns));dynamics(p,195,'mp',12);wedge(p,195,'crescendo',12);wedge(p,195,'stop',16)
for p,o in [('v1',5),('v2',4)]:
 put(p,196,f'Eb{o}:w:ts');put(p,197,f'Eb{o}:q.:te Bb{o}:e:ts Bb{o}:h:te');put(p,198,f'Ab{o}:w');dynamics(p,196,'mf')
put('va',196,'Gb3:h Bb3:h');put('va',197,'Cb4:q. Eb4:e:ts Eb4:h:te');put('va',198,'F4:q:ss Eb4:q Db4:q Cb4:q:se');dynamics('va',196,'mf')
put('vc',196,'Eb2:w');put('vc',197,'Ab2:w');put('vc',198,'Db2:h Db3:h');dynamics('vc',196,'mf')
put('cb',196,'Eb3:q r:q r:h');put('cb',197,'Ab3:q r:q r:h');put('cb',198,'Db3:q r:q Db4:q r:q');dynamics('cb',196,'mf');words('cb',196,'pizz.')
# ---- 结束：02_extend_198.py ----

# ---- 原录入段：02_extend_204.py ----
"""PDF54 upper system: 199–204."""
SYSTEMS.add(199);REHEARSALS[204]='U'
for p,ns in [('fl','Db6 Cb6 Bb5 Ab5 F5'),('v1','Db6 Cb6 Bb5 Ab5 F5'),('ob','Db5 Cb5 Bb4 Ab4 F4'),('v2','Db5 Cb5 Bb4 Ab4 F4'),('va','F4 Eb4 Db4 Cb4 Bb3')]:
 a,b,c,d,e=ns.split();put(p,199,f'{a}:e:ss {b}:e {c}:e:se {d}:e:ts:ss {d}:q:te {e}:q:se')
dynamics('ob',199,'mf');words('ob',199,'1.')
for p,n200,n201,n202 in [('fl','Gb5','Bb5','Ab5'),('ob','Gb4','Cb5','Bb4')]:
 put(p,200,n200+':w');put(p,201,'r:h r:q '+n201+':q:ss');put(p,202,n202+':w:se')
for p,ns1,ns2 in [('cl','Db4:e:ss Eb4:e F4:e','Ab4:h Db5:e C5:e Db5:e Bb4:e:ts'),('bs','Cb3:e:ss Db3:e Eb3:e','Gb3:h Cb4:e Bb3:e Cb4:e Ab3:e:ts')]:
 put(p,199,seq('r:h r:q')+tri(ns1));put(p,200,ns2);put(p,201,('Bb4' if p=='cl' else 'Ab3')+':w:te:se');dynamics(p,199,'mf',12);words(p,199,'1.',12)
for p,a,b,c in [('fl','Eb5','F5','Gb5'),('ob','Eb4','F4','Gb4'),('v1','Eb5','F5','Gb5'),('v2','Eb4','F4','Gb4'),('va','Bb3','Db4','D4')]:put(p,203,f'{a}:q.:ten {b}:e:ten:ts {b}:q:te:ten {c}:q:ten')
for p,n in [('fl','Bb5'),('ob','Bb4')]:put(p,204,n+':w');dynamics(p,204,'mf');wedge(p,204,'diminuendo');wedge(p,204,'stop',16)
for p,a,b,c,d in [('tb','Ab3+Db4','Ab3+D4','Bb3+Eb4','Bb3+D4'),('bt','Db3','F3','Gb3','F3')]:
 put(p,199,f'r:h r:e {a}:q.:ten');put(p,201,f'r:q {b}:e:ten {b}:e:st r:e {b}:q.:ten');put(p,202,f'r:q {b}:e:st r:e r:e {b}:q.:ten')
 put(p,203,f'{c}:h:ten r:e {d}:q.:ten');wedge(p,203,'crescendo',10);wedge(p,203,'stop',16)
 n=c if p=='tb' else 'F3';put(p,204,f'r:q {n}:e:st r:e r:e {n}:q.:ten');dynamics(p,204,'mf')
for p in ('pf','gt'):
 for m,ch in [(199,'Gbmaj9'),(200,'Cbmaj7'),(201,'Fdim7'),(202,'Bb7'),(204,'Ebm9')]:put(p,m,'slash:q slash:q slash:q slash:q');direction(p,m,'harmony',ch)
 put(p,203,'slash:q slash:q r:e slash:q.');direction(p,203,'harmony','Ebm9');direction(p,203,'harmony','Bb7b9',10)
for m in range(199,205):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('vo2',204,seq('r:e Eb4:e Eb4:e F4:e Gb4:e F4:e:ts')+tri('F4:e:te Eb4:e Db4:e'));lyrics('vo2',204,['わ','か','っ','ちゃ','く','ー','れ','な'])
put('v1',200,'Gb5:w');put('v2',200,'Gb4:w');put('va',200,'Eb4:h:ss Db4:h:se')
for p,a,b,c in [('v1','F5','Cb6','Bb5'),('v2','F4','Cb5','Bb4'),('va','Cb4','Db4','D4'),('vc','F2','F3','Bb2')]:
 es=seq(f'{a}:h. {b}:q');es[1]['art']='scoop';es[1]['articulations']=['scoop'];put(p,201,es);put(p,202,c+':w')
put('vc',199,'Gb2:w');put('vc',200,'Cb3:w');put('vc',203,'Eb2:h:ten:ts Eb2:e:te:ten Bb2:q.:ten')
for p,n in [('v1','Bb5'),('v2','Bb4'),('va','Eb4'),('vc','Eb2')]:put(p,204,n+':w'+(':ts' if p!='vc' else ''));dynamics(p,204,'mf')
put('cb',199,'Gb3:q r:q r:h');put('cb',200,'Cb4:q r:q r:h');put('cb',201,'F3:q r:q r:q F4:q');put('cb',202,'Bb3:q r:q r:h');put('cb',203,'Eb3:q r:q Eb3:q Bb3:q');put('cb',204,'Eb3:q F3:q Gb3:q Bb3:q');dynamics('cb',204,'mf')
# The short curved approach in 194 is a scoop into the target note.
for p in ('vc','cb'):
 es=data[p][194][1];es[0].pop('gliss_start',None);es[1].pop('gliss_stop',None);es[1]['art']='scoop';es[1]['articulations']=['scoop']
# ---- 结束：02_extend_204.py ----

# ---- 原录入段：02_extend_210.py ----
"""PDF54 lower system: 205–210."""
SYSTEMS.add(205)
for p,n205,n207,n208,n209,n210 in [('tb','Cb4+Eb4','Bb3+F4','Cb4+Eb4','Cb4+D4','Bb3+D4'),('bt','F3','Ab3','Gb3','Ab3','F3')]:
 put(p,205,f'{n205}:e:ten {n205}:e:st r:e {n205}:e:ts {n205}:h:te');wedge(p,205,'crescendo',6);wedge(p,205,'stop',16)
 put(p,206,f'{n205}:e:ten {n205}:e:st r:q r:q {n205}:q:ten')
 put(p,207,f'{n207}:e:ten {n207}:e:st r:e {n207}:e:st r:e {n207}:q.:ten')
 put(p,208,f'r:q {n208}:e:st r:e r:e {n208}:q.:ten');put(p,209,n209+':w');put(p,210,n210+':w')
for p in ('pf','gt'):
 for m,ch in [(205,'Abm6'),(206,'Db6add9'),(207,'Gbmaj9'),(208,'Cbmaj7'),(209,'Fdim7'),(210,'Bb7')]:put(p,m,'slash:q slash:q slash:q slash:q');direction(p,m,'harmony',ch)
for m in range(205,211):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('vo1',205,seq('r:q r:e Gb4:e:ts Gb4:e:te F4:e:ts')+tri('F4:e:te Gb4:e F4:e'));lyrics('vo1',205,['そん','ー','な','ー','き','み'])
s2_vocal('vo1',206,'Cb4:h r:h',['に'])
s2_vocal('vo1',207,'r:e Db4:e Eb4:e F4:e Gb4:e Ab4:e Bb4:e Ab4:e:ts',['い','え','る','と','す','れ','ば'])
s2_vocal('vo1',208,'Ab4:h.:te r:q',['ー'])
put('vo1',209,seq('r:q r:e Cb5:e:ts Cb5:e:te Bb4:e:ts')+tri('Bb4:e:te Ab4:e Gb4:e'));lyrics('vo1',209,['か','ー','え','ー','る','ま'])
put('vo1',210,seq('F4:q r:e D4:e Ab4:e Gb4:e:ts')+tri('Gb4:e:te Gb4:e Ab4:e'));lyrics('vo1',210,['で','ま','っ','て','ー','い','て'])
s2_vocal('vo2',205,'Cb4:h. r:q',['い'])
put('vo2',206,seq('r:e Ab3:e Bb3:e Cb4:e Eb4:e Db4:e:ts')+tri('Db4:e:te Cb4:e Ab3:e'));lyrics('vo2',206,['ほ','ん','と','に','そう','ー','だ','ろう'])
s2_vocal('vo2',207,'Bb3:h. r:q',['か'])
put('vo2',208,seq('r:e Bb3:e Cb4:e Bb3:e Db4:e Db4:e:ts')+tri('Db4:e:te Cb4:e Bb3:e'));lyrics('vo2',208,['は','な','れ','は','し','ー','な','い'])
s2_vocal('vo2',209,'Ab3:h. Cb4:q',['よ','ず'])
put('vo2',210,seq('Bb3:q r:e Bb3:e D4:e Eb4:e:ts')+tri('Eb4:e:te Eb4:e F4:e'));lyrics('vo2',210,['っと','ま','っ','て','ー','い','て'])
for p,a,b,c,d,e in [('v1','Bb5','Eb6','F6','Db6','Cb6'),('v2','Bb4','Eb5','F5','Db5','Cb5'),('va','Eb4','Ab4','Ab4','F4','Eb4')]:
 put(p,205,f'{a}:q.:te {b}:e:ts {b}:h:te');put(p,206,c+':w');put(p,207,d+':w');put(p,208,e+':w')
for p,o in [('v1',5),('v2',4)]:
 put(p,209,f'F{o}:e:ss Gb{o}:e Ab{o}:e Bb{o}:e:ts Bb{o}:q:te:se Cb{o+1}:q')
 put(p,210,f'D{o+1}:q:ss Eb{o+1}:q:se F{o+1}:h')
put('va',209,'Eb4:e:ss E4:e F4:e Gb4:e:ts Gb4:q:te:se Ab4:q');put('va',210,'F4:q:ss D4:q:se F4:h')
put('vc',205,'Ab2:w');put('vc',206,'Db2:q Ab2:q Eb3:h');put('vc',207,'Gb2:w');put('vc',208,'Cb3:w');put('vc',209,'F2:h. Cb3:q');put('vc',210,'Bb2:w')
for m,ns in [(205,'Ab3 Bb3 Cb4 Ab3'),(206,'Db3 Eb3 F3 Ab3'),(207,'Gb3 Gb3 Gb3 Db3'),(208,'Cb3 Bb2 Ab2 Gb2'),(209,'F2 Gb2 Ab2 Cb3'),(210,'Bb2 F2 Gb2 Ab2')]:put('cb',m,' '.join(n+':q' for n in ns.split()))
# ---- 结束：02_extend_210.py ----

# ---- 原录入段：02_extend_216.py ----
"""PDF55: measures 211–216."""
SYSTEMS.add(211);TEMPOS.update({211:105,214:110});REHEARSALS[213]='V'
for p in ('pic','v1'):words(p,211,'accel.',6)
for p in ('fl','ob'):
 put(p,211,join(tri('Eb5:e:ss Db5:e Eb5:e'),tri('F5:e Gb5:e Ab5:e:se'),seq('Bb5:e:ss Cb6:e Db6:q:se')))
 put(p,212,join(tri('Eb6:e:ss Db6:e Cb6:e'),tri('Bb5:e Ab5:e Gb5:e:se'),tri('F5:e:ss Eb5:e Db5:e:se'),seq('Bb4:q:ten')));dynamics(p,211,'mf')
put('cl',211,join(tri('F4:e:ss Eb4:e F4:e'),tri('G4:e Ab4:e Bb4:e:se'),seq('C5:e:ss Db5:e Eb5:q:se')))
put('cl',212,join(tri('F5:e:ss Eb5:e Db5:e'),tri('C5:e Bb4:e Ab4:e:se'),tri('G4:e:ss F4:e Eb4:e:se'),seq('C4:q:ten')));dynamics('cl',211,'mf')
for p,n in [('fl','Gb5'),('ob','Gb4')]:put(p,213,n+':w');dynamics(p,213,'mf')
for p,a,b,c,d,hi,lo,mid,end in [('cl','F4','Gb4','Ab4','Bb4','C5','Eb4','F4','F4'),('bs','F3','Gb3','Ab3','Bb3','Cb4','Eb3','F3','Eb3')]:
 put(p,213,f'r:h {a}:e:ten:ss {b}:s:se r:s {c}:e:ten:ss {d}:s:se r:s');dynamics(p,213,'mf',8);words(p,213,'a2',8)
 put(p,214,f'{hi}:h:ts {hi}:e:te {lo}:e {mid}:e {lo}:e');put(p,215,f'{end}:h r:h')
for p,a,b,c,d,e in [('pic','Eb5','D5','Db5','Bb5','Gb5'),('fl','Eb5','D5','Db5','Bb5','Gb5'),('ob','Eb5','D5','Db5','Bb5','Gb5'),('cl','Db5','C5','C5','Ab5','F5'),('bs','Cb4','Bb3','Bb3','Ab4','F4'),('v1','Eb6','D6','Db6','Bb6','Gb6'),('v2','Eb5','D5','Db5','Bb5','Gb5'),('va','Bb4','Ab4','Bb4','Eb5','Db5')]:
 second_end=b if p in ('pic','fl','ob','v1','v2') else a
 put(p,216,f'{a}:e:ten:ss {b}:s:se r:s {c}:e:ten:ss {second_end}:s:se r:s {d}:e:ten {d}:q:ten {e}:e:ten')
 if p in ('fl','ob','cl','bs'):words(p,216,'a2')
dynamics('pic',216,'mf')
for p,n in [('tb','Bb3+Eb4'),('bt','Gb3')]:put(p,211,n+':w:ts');put(p,212,n+':w:te')
for p,n in [('tr1','Db5'),('tr23','F4+Bb4'),('tb','Ab3+Cb4'),('bt','Eb3')]:put(p,213,f'r:q {n}:e:st r:e r:e {n}:q.:ten');dynamics(p,213,'mf')
for p,a,b,c,d in [('tr1','Bb4','Ab4','Gb4','F4'),('tr23','Bb4','Ab4','Gb4','F4'),('tb','Ab3','Gb3','F3','Eb3'),('bt','Ab3','Gb3','F3','Eb3')]:put(p,214,f'{a}:e:ten:ss {b}:s:se r:s r:e {c}:e:st r:e {d}:q.:ten')
words('tb',214,'a2')
for p,n in [('tr1','F4'),('tr23','Bb3+Db4'),('tb','Db3+Eb3'),('bt','Bb2')]:put(p,215,f'r:q {n}:e:st r:e r:e {n}:q.:ten')
for p,a,b,c,d,e in [('tr1','F4','E4','Eb4','C5','Ab4'),('tr23','F4','E4','Eb4','C5','Ab4'),('tb','Eb3','D3','Db3','Bb3','Gb3'),('bt','Eb3','D3','Db3','Bb3','Gb3')]:put(p,216,f'{a}:e:ten:ss {b}:s:se r:s {c}:e:ten:ss {a}:s:se r:s {d}:e:ten {d}:q:ten {e}:e')
words('tb',216,'a2');put('ti',212,'Eb3:q Eb3:q Eb3:q Eb3:q')
for p in ('pf','gt'):
 for m in range(211,217):put(p,m,'slash:q slash:q slash:q slash:q')
 for m,ch in [(211,'Ebm7'),(213,'Abm9'),(214,'Db7'),(215,'Gbmaj7'),(216,'Cbmaj7')]:direction(p,m,'harmony',ch)
for m in range(211,217):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s2_vocal('vo1',211,'Gb4:w',['と']);s2_vocal('vo2',211,'Eb4:w',['と'])
for p,n in [('v1','Eb6'),('v2','Eb5'),('va','Gb4'),('vc','Eb2')]:put(p,211,n+':w')
for p,ns in [('v1','Eb6 Db6 Cb6 Bb5 Ab5 Gb5 F5 Eb5 Db5 Gb5'),('v2','Eb5 Db5 Cb5 Bb4 Ab4 Gb4 F4 Eb4 Db4 Gb4'),('va','Eb4 Db4 Cb4 Bb3 Ab3 Gb3 F3 Eb3 Db3 Gb3')]:
 a,b,c,d,e,f,g,h,i,j=ns.split();put(p,212,join(tri(f'{a}:e:ss {b}:e {c}:e'),tri(f'{d}:e {e}:e {f}:e:se'),tri(f'{g}:e:ss {h}:e {i}:e:se'),seq(j+':q:ten')))
put('vc',212,'Eb2:h Bb2:q Eb2:q')
put('v1',213,'Bb5:q:ss Cb6:q:se Db6:h');put('v2',213,'Bb4:q:ss Cb5:q:se Db5:h');put('va',213,'Cb4:h Eb4:h');put('vc',213,'Ab2:w')
for p in ('v1','v2','va','vc','cb'):dynamics(p,213,'mf')
for p,ns in [('v1','Ab5 Db6 Db6 Eb6 F6 Eb6 Db6'),('v2','Ab4 Db5 Db5 Eb5 F5 Eb5 Db5'),('va','F4 F4 F4 Gb4 Ab4 F4 Ab4')]:
 a,b,c,d,e,f,g=ns.split();put(p,214,f'{a}:e:ss {b}:e {c}:e {d}:e:se {e}:e:ss {f}:e {g}:q:se')
put('vc',214,'Db3:q:ss Ab3:q:se Eb4:q:ss Db3:q:se')
for p,n in [('v1','Bb5'),('v2','Bb4'),('va','Db4')]:put(p,215,n+':w')
put('vc',215,'Gb2:h Gb3:h');put('vc',216,'Cb3:w')
put('cb',211,'Eb3:q r:q Eb3:q r:q');put('cb',212,'Eb3:q r:q Bb3:q Eb3:q')
for m,ns in [(213,'Ab3 Eb3 Db3 Cb3'),(214,'Db3 Ab3 Db3 Ab2'),(215,'Gb2 Ab2 Bb2 Db3'),(216,'Cb3 Bb2 Cb3 Eb3')]:put('cb',m,' '.join(n+':q' for n in ns.split()))
dynamics('cb',213,'mf')
# ---- 结束：02_extend_216.py ----

# ---- 原录入段：02_extend_223.py ----
"""PDF56: measures 217–223."""
SYSTEMS.add(217);REHEARSALS[221]='W'
for p in ('pic','v1'):words(p,221,'rit.')
for p,n in [('pic','Ab5'),('fl','Ab5'),('ob','Ab5'),('cl','G5'),('bs','F4')]:put(p,217,n+':h. r:q')
for p,o in [('fl',5),('ob',4),('v1',5),('v2',4)]:
 put(p,219,join(seq(f'Bb{o}:q:ts:ss'),tri(f'Bb{o}:e:te Ab{o}:e Gb{o}:e'),seq(f'F{o}:q:se'),tri(f'Gb{o}:e:ss F{o}:e Eb{o}:e:se')))
 put(p,220,f'Db{o}:e:ss D{o}:e Eb{o}:e E{o}:e:se F{o}:e Bb{o}:q.')
put('fl',221,seq('r:q')+tri('Bb4:e:ss C5:e Db5:e')+seq('Eb5:h:se'));dynamics('fl',221,'mf',4)
for p in ('ob','v1'):
 put(p,221,seq('r:e Eb5:e:ss Bb5:e Ab5:e Gb5:e F5:e:ts')+tri('F5:e:te Gb5:e F5:e'));dynamics(p,221,'mf',2)
for p in ('fl','ob','v1'):
 put(p,222,seq('Eb5:h'+(':se' if p!='fl' else '')+' D5:e:ss Eb5:e:ts')+tri('Eb5:e:te F5:e Gb5:e'));put(p,223,'Eb5:w:se');dynamics(p,222,'mp');wedge(p,223,'diminuendo');wedge(p,223,'stop',16)
put('cl',221,seq('r:q')+tri('E4+E5:e:ss F4+F5:e G4+G5:e')+seq('Ab4+Ab5:h:se'));dynamics('cl',221,'mf',4)
put('cl',222,seq('F4+F5:h E4+E5:e:ss F4+F5:e:ts')+tri('F4+F5:e:te G4+G5:e Ab4+Ab5:e'));put('cl',223,'F4+F5:w:se');dynamics('cl',222,'mp');wedge('cl',223,'diminuendo');wedge('cl',223,'stop',16)
put('bs',221,'Ab2+Ab3:h Gb2+Gb3:h');put('bs',222,'F2+F3:h Bb2+Bb3:h');put('bs',223,'Eb2+Eb3:w');dynamics('bs',221,'mf');dynamics('bs',222,'mp');wedge('bs',223,'diminuendo');wedge('bs',223,'stop',16)
for p in ('hn12','hn34'):
 put(p,217,'Eb4:h:ss Cb5:q Bb4:q');dynamics(p,217,'mf');words(p,217,'a2')
 put(p,218,'F4+A4:h A4+F5:h:se');put(p,219,'r:q Bb4+Db5:q:ss C5+Eb5:q Db5+F5:q:se');put(p,220,'Bb4+D5:h:ss D5+F5:h:se');wedge(p,220,'crescendo');wedge(p,220,'stop',16)
put('hn12',221,'F5:w:ts');putv('hn12',221,2,'Bb4:w:ts');put('hn12',222,'F5:w:te');putv('hn12',222,2,'Bb4:h:te A4:h');put('hn12',223,'Bb4+Db5:w')
put('hn34',221,'Gb4+F5:w:ts');put('hn34',222,'Gb4+F5:w:te');put('hn34',223,'F4+Db5:w')
for p in ('hn12','hn34'):dynamics(p,221,'mf')
for p,n,after,n218,n219,n220,n220b in [('tr1','Bb4','E4','Cb5','Cb5','Cb5','Eb5'),('tr23','Db4+F4','Db4+Fb4','E4+Gb4','F4+Ab4','F4+A4','A4+C5'),('tb','Eb3+Ab3','D3','Gb3+Bb3','Ab3+Cb4','G3+Bb3','Bb3+Db4'),('bt','Cb3','Cb3','D3','Eb3','Eb3','G3')]:
 put(p,217,f'{n}:h:ts {n}:e:te {after}:q.:ten');wedge(p,217,'crescendo');wedge(p,217,'stop',10)
 put(p,218,n218+':w');wedge(p,218,'crescendo');wedge(p,218,'stop',16)
 put(p,219,f'r:q {n219}:e:st r:e r:e {n219}:e:st {n219}:e:st r:e')
 put(p,220,f'{n220}:h:ss {n220b}:h:se');wedge(p,220,'crescendo');wedge(p,220,'stop',16)
words('tb',217,'a2',10)
put('ti',223,'Eb3:w:tr');dynamics('ti',223,'mp');wedge('ti',223,'diminuendo');wedge('ti',223,'stop',16)
for p in ('pf','gt'):
 for m,ch in [(217,'Fdim7'),(218,'Bb7'),(219,'Ebm9'),(220,'Gm7b5')]:put(p,m,'slash:q slash:q slash:q slash:q');direction(p,m,'harmony',ch)
 for m,chs in [(221,['Abm7','Abm7/Gb']),(222,['Fm7b5','Bb7'])]:
  put(p,m,'slash:q slash:q slash:q slash:q' if p=='pf' else 'slash:h slash:h')
  for off,ch in zip((0,8),chs):direction(p,m,'harmony',ch,off)
 put(p,223,'slash:w');direction(p,223,'harmony','Ebm9')
for m in range(217,224):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('vo1',221,seq('r:e Eb4:e Bb4:e Ab4:e Gb4:e F4:e:ts')+tri('F4:e:te Gb4:e F4:e'));lyrics('vo1',221,['ガ','キ','の','わ','が','ー','ま','ま'])
put('vo1',222,seq('Eb4:h D4:e Eb4:e:ts')+tri('Eb4:e:te F4:e Gb4:e'));lyrics('vo1',222,['に','は','か','ー','て','ん']);s2_vocal('vo1',223,'Eb4:w',['わ'])
for p,ns in [('v1','Ab6 Bb6 Cb7 Bb6 Ab6'),('v2','Ab5 Bb5 Cb6 Bb5 Ab5'),('va','Eb5 Gb5 Ab5 Gb5 F5')]:
 a,b,c,d,e=ns.split();put(p,217,f'{a}:e:ss {b}:e {c}:e:se {d}:e:ts:ss {d}:q:te {e}:q:se')
put('v1',218,'F6:h Cb6:q:ss Db6:q:se');put('v2',218,'F5:h Cb5:q:ss Db5:q:se');put('va',218,'D5:h D4:q:ss F4:q:se')
put('va',219,join(seq('Gb4:q:ts:ss'),tri('Gb4:e:te F4:e Eb4:e'),seq('Db4:q:se'),tri('Eb4:e:ss Db4:e Cb4:e:se')))
put('va',220,'Bb3:e:ss Cb4:e Bb3:e Cb4:e:se Db4:e Gb4:q.')
put('v2',221,seq('r:e Eb4:e Bb4:e Ab4:e Gb4:e F4:e:ts')+tri('F4:e:te Gb4:e F4:e'));dynamics('v2',221,'mf',2)
put('v2',222,seq('Eb4:h D4:e Eb4:e:ts')+tri('Eb4:e:te F4:e Gb4:e'));put('v2',223,'Gb4:w');dynamics('v2',222,'mp');wedge('v2',223,'diminuendo');wedge('v2',223,'stop',16)
put('va',221,seq('r:e Gb4:e Db5:e Cb5:e Bb4:e Ab4:e:ts')+tri('Ab4:e:te Bb4:e Ab4:e'));dynamics('va',221,'mf',2)
put('va',222,seq('Cb5:h F4:e Gb4:e:ts')+tri('Gb4:e:te Ab4:e Bb4:e'));put('va',223,'Db5:w');dynamics('va',222,'mp');wedge('va',223,'diminuendo');wedge('va',223,'stop',16)
put('vc',217,'F3:h F2:h');put('vc',218,'Bb2:q F3:q Bb3:h');put('vc',219,'Eb3:h Eb2:h');put('vc',220,'G2:w')
for m,ns in [(217,'F2 F2 Gb2 Ab2'),(218,'Bb2 Cb3 Bb2 F3'),(219,'Eb3 Eb3 Db3 Bb2'),(220,'G2 G2 Eb3 G2')]:put('cb',m,' '.join(n+':q' for n in ns.split()))
for p in ('vc','cb'):
 put(p,221,'Ab2:h Gb2:h');put(p,222,'F2:h Bb2:h');put(p,223,('Eb2' if p=='vc' else 'Eb3')+':w');dynamics(p,221,'mf');dynamics(p,222,'mp');wedge(p,223,'diminuendo');wedge(p,223,'stop',16)
words('cb',221,'arco')
# ---- 结束：02_extend_223.py ----


# Visual reproof 2026-12-02: confirmed against PDF pages 31–56.
VISUAL_REPROOF = [('bs', [25], 1, {'C4': 'Cb4'}), ('v2', [27], 1, {'C5': 'Cb5'}), ('vc', [41], 1, {'C3': 'Cb3'}), ('vc', [43], 1, {'C4': 'Cb4'}), ('hn12', [56, 60], 1, {'G4': 'Gb4'}), ('hn34', [56, 60], 1, {'G4': 'Gb4'}), ('ob', [60], 1, {'C5': 'Cb5'}), ('cl', [60], 1, {'D4': 'Db4'}), ('tr23', [60], 1, {'D4': 'Db4'}), ('cl', [113], 1, {'D5': 'Db5'}), ('hn12', [150], 1, {'G4': 'Gb4'}), ('hn34', [150], 1, {'G4': 'Gb4'}), ('tr23', [154], 1, {'D5': 'Db5'}), ('bt', [154], 1, {'C4': 'Cb4'}), ('tr1', [218, 219, 220], 1, {'Cb5': 'C5'}), ('tr23', [218], 1, {'Gb4': 'G4'})]
for _part,_bars,_staff,_mapping in VISUAL_REPROOF:
    for _bar in _bars:
        for _event in data[_part][_bar][_staff]:
            if 'pitch' in _event:
                _event['pitch'] = '+'.join(_mapping.get(_p,_p) for _p in _event['pitch'].split('+'))


# Independent glissando numbers avoid cross-staff pairing ambiguity on import.
_reproof_make_score = make_score
def make_score():
    score = _reproof_make_score()
    harp = score.find("part[@id='hp']")
    for number,bars in enumerate(((16,),(18,),(32,),(34,),(44,45)),1):
        for bar in bars:
            for slide in harp.find("measure[@number='%s']"%bar).findall('.//slide'):
                slide.set('number',str(number))
    return score

# User-verified vocal edits from native score, 2026-12-03; authoritative.
_vocal135=data['vo2'][135][1]
assert _vocal135[3]['pitch']=='Eb4' and _vocal135[4]['pitch']=='Eb4'
_vocal135[3].update(pitch='F4',type='16th',dur=1)
_vocal135.insert(4,seq('Eb4:s:ts')[0])
_vocal135[5]['tie_stop']=True

if __name__=='__main__':save_score(OUT/'02_wagamama-highway.musicxml')
