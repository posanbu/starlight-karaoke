"""Manual visual transcription, song 03, source PDF pp.59 onward."""
from pathlib import Path
exec((Path(__file__).parent/'musicxml_core.py').read_text())
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'中间产物'/'重建输出'
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True)
TITLE='MEDAL SUZDAL PANIC ◎○●'
CREATORS=[('lyricist','Kanata NAKAMURA'),('composer','Keiichi HIROKAWA'),('arranger','Orchestrated by Kuniyuki TAKAHASHI'),('arranger','Additional orchestration by Ryunosuke KASAI')]
N=322;CHECKPOINT=322;BASE_KEY=0
DESCRIPTION='Complete first draft, manually transcribed from source PDF pp.59–81, measures 1–322. Visual reproof completed 2026-12-02; native file consistency checked. Live playback and final layout review pending.'
PARTS=[
('fl','Flute 1,2','Fl.1,2',['G2'],0,74,None),('ob','Oboe 1,2','Ob.1,2',['G2'],0,69,None),
('cl','Clarinet 1,2 in B♭','Cl.1,2',['G2'],2,72,(-1,-2,0)),('bs','Bassoon 1,2','Bsn.1,2',['F4'],0,71,None),
('hn12','Horn 1,2 in F','Hrn.1,2',['G2'],1,61,(-4,-7,0)),('hn34','Horn 3,4 in F','Hrn.3,4',['G2'],1,61,(-4,-7,0)),
('tr1','Trumpet 1 / Piccolo Trumpet in B♭','Trp.1',['G2'],2,57,(-1,-2,0)),('tr23','Trumpet 2,3 in B♭','Trp.2,3',['G2'],2,57,(-1,-2,0)),
('tb','Trombone 1,2','Trb.1,2',['F4'],0,58,None),('bt','Bass Trombone','B.Trb.',['F4'],0,58,None),('tu','Tuba','Tub.',['F4'],0,59,None),
('ti','Timpani','Timp.',['F4'],0,48,None),('bd','Bass Drum','B.D.',['percussion'],None,117,None),('cy','Crash Cymbals / Suspended Cymbal','C.Cyms.',['percussion'],None,120,None),('sn','Snare Drum / Wind Chimes','S.D.',['percussion'],None,1,None),
('xy','Glockenspiel / Tubular Bells','Glock.',['G2'],0,10,(0,0,2)),('hp','Harp','Hp.',['G2','F4'],0,47,None),('pf','Piano','Pf.',['G2','F4'],0,1,None),('gt','Electric Guitar','E.Gt.',['G2'],0,30,(0,0,-1)),
('vo','Vocals（神楽ひかり・露崎まひる）','Vo.',['G2'],0,54,None),
('v1','Violin I','Vln.I',['G2'],0,49,None),('v2','Violin II','Vln.II',['G2'],0,49,None),('va','Viola','Vla.',['C3'],0,49,None),('vc','Violoncello','Vc.',['F4'],0,49,None),('cb','Contrabass','Cb.',['F4'],0,49,(0,0,-1))]
GROUP_START={0:('Woodwinds',1),4:('Brass',2),11:('Percussion',3),20:('Strings',4)}
GROUP_END={3:1,10:2,15:3,24:4};PERCUSSION_MIDI={'bd':36,'cy':50,'sn':39}
TIME_CHANGES={1:(4,4),9:(3,4),10:(4,4)};KEY_CHANGES={1:0};TEMPOS={1:120};REHEARSALS={1:'A',10:'B'};SYSTEMS={1,6,10}
data={p[0]:{m:{st:[] for st in range(1,len(p[3])+1)} for m in range(1,N+1)} for p in PARTS}
for m in (1,3,5,7):put('sn',m,'u:s:gr u:s:gr u:e u:e u:q:tr u:s u:s u:s u:s u:q:tr')
for m in (2,4,6):
 es=seq('u:s:acc u:s u:s:acc u:s u:s u:s:acc u:s u:s u:e u:e u:e u:e');es[-1]['trem']=2;put('sn',m,es)
put('sn',8,'u:s:acc u:s u:s:acc u:s u:s u:s:acc u:s u:s u:e:acc r:e r:q')
dynamics('sn',1,'f');words('sn',1,'Snare Drum')
for m in (5,6,7):put('bd',m,'u:q u:q u:q u:q')
put('bd',8,'u:q u:q u:q:acc r:q');dynamics('bd',5,'mf')
for p,o in [('v1',4),('v2',4),('va',3),('vc',2),('cb',2)]:
 s=seq('r:q')+sept(f'G{o}:s:ss Ab{o}:s Bb{o}:s C{o+1}:s D{o+1}:s Eb{o+1}:s F{o+1}:s:se')
 es=seq(f'G{o+1}:h:acc:ts' if p in ('v1','v2','va') else f'G{o+1}:e:acc r:e r:q')
 if p in ('v1','v2','va'):es[0]['trill']=True
 put(p,8,s+es);dynamics(p,8,'f',4)
 if p in ('v1','v2','va'):put(p,9,seq(f'G{o+1}:h:te:ts G{o+1}:e:te')+tri(f'G{o+1}:s:ss Ab{o+1}:s Bb{o+1}:s'))
 else:put(p,9,f'r:h r:e G{o+1}:t:ss F{o+1}:t Eb{o+1}:t Db{o+1}:t')
# Source p.60, second system, bars10–13.
for p,o,gr,n in [('fl',6,'D6:s:gr E6:s:gr F6:s:gr','G6'),('ob',5,'D5:s:gr E5:s:gr F5:s:gr','G5'),('cl',5,'E5:s:gr F#5:s:gr G5:s:gr','A5')]:
 for m in (10,11,12):
  es=seq((gr+' ' if m==10 else '')+n+':w:ts'+('' if m==10 else ':te'));es[-1]['trill']=True;put(p,m,es)
 es=seq(n+':h:te')
 if p=='cl':es+=sext('Bb5:s:ss A5:s G5:s F#5:s E5:s D5:s:se')+sext('F#5:s:ss E5:s D5:s C#5:s Bb4:s A4:s')
 else:es+=sext(f'Ab{o}:s:ss G{o}:s F{o}:s E{o}:s D{o}:s C{o}:s:se')+sext(f'E{o}:s:ss D{o}:s C{o}:s B{o-1}:s Ab{o-1}:s G{o-1}:s')
 put(p,13,es);dynamics(p,10,'mf');words(p,10,'a2')
for p,ns in [('hn12',['D5+G5','C5+F5','C5+E5','C5+F5']),('hn34',['B4+G5','A4+F5','A4+E5','A4+F5']),('tr1',['D5','C5','B4','C5']),('tr23',['F#4+A4','E4+G4','D4+G4','E4+G4']),('tb',['G3+C4','F3+Bb3','F3+A3','F3+Bb3'])]:
 for m,n in zip(range(10,14),ns):put(p,m,f'{n}:h.:ts {n}:e:te '+('r:e' if m==13 and p!='tb' else f'r:s {n}:s'))
 dynamics(p,10,'f');words(p,10,'marc.')
words('tr1',10,'Trumpet')
for p,n in [('bs','C2+C3'),('tu','C2')]:
 for m in (10,11,13):put(p,m,f'{n}:h.:ts {n}:e:te r:s {n}:s')
 dynamics(p,10,'f');words(p,10,'marc.')
for m,n in [(10,'E3'),(11,'D3'),(13,'D3')]:put('bt',m,f'{n}:h.:ts {n}:e:te r:s {n}:s')
dynamics('bt',10,'f');words('bt',10,'marc.')
for p,ns in [('bs',['C2+C3','Bb2+Bb3','A2+A3','F2+F3','C2+C3','Bb2','Ab2','F2']),('bt',['C3','Bb3','A3','F3','C3','Bb2','Ab2','F2']),('tu',['C2','Bb2','A2','F2','C2','Bb1','Ab1','F1'])]:
 a,b,c,d,e,f,g,h=ns
 put(p,12,tri(f'{a}:e r:e {b}:e:ts')+tri(f'{b}:e:te {c}:e {d}:e')+tri(f'{e}:e {f}:e {g}:e')+seq(f'{h}:e r:s {h}:s'))
put('ti',10,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',10,'f')
put('bd',10,'u:q:ls r:q r:h');dynamics('bd',10,'f')
put('cy',10,'u:w:ls');dynamics('cy',10,'f');words('cy',10,'Crash Cymbals')
put('bd',13,'u:w:tr:ts');dynamics('bd',13,'mp');wedge('bd',13,'crescendo')
put('hp',11,seq('G6:t F6:t E6:t D6:t C6:t Bb5:t A5:t')+[{'forward':True,'dur':Fraction(25,2)}])
put('hp',11,[{'forward':True,'dur':Fraction(8)}]+seq('G3:h'),2);dynamics('hp',11,'f');words('hp',11,'gliss. ↓',Fraction(7,2));words('hp',11,'gliss. ↑',8)
for p,n in [('v1','C6'),('v2','C6'),('va','C5'),('vc','C3'),('cb','C3')]:put(p,10,f'{n}:e:se r:e r:q r:h')
for p in ('v1','v2'):
 put(p,11,'r:h r:q r:e F4:t:ss G4:t A4:t Bb4:t:se')
 put(p,12,tri('C5:e r:e Bb4:e:ts')+tri('Bb4:e:te A4:e F4:e')+seq('C4:h:ts'))
 o=6 if p=='v1' else 5
 put(p,13,seq('C4:e:te r:e r:q')+sext(f'Ab{o}:s:ss G{o}:s F{o}:s E{o}:s D{o}:s C{o}:s:se')+sext(f'E{o}:s:ss D{o}:s C{o}:s B{o-1}:s Ab{o-1}:s G{o-1}:s'))
for p,n in [('va','C3'),('vc','C2'),('cb','C3')]:
 put(p,11,seq(f'r:q r:e {n}:s {n}:s')+tri(f'{n}:e r:e {n}:e')+tri(f'r:e {n}:e {n}:e'))
for p,ns in [('va',['C3','Bb4','A4','F4','C4','Bb3','Ab3','F3']),('vc',['C2','Bb3','A3','F3','C3','Bb2','Ab2','F2'])]:
 a,b,c,d,e,f,g,h=ns;put(p,12,tri(f'{a}:e r:e {b}:e:ts')+tri(f'{b}:e:te {c}:e {d}:e')+tri(f'{e}:e {f}:e {g}:e')+seq(f'{h}:e r:s {h}:s'))
put('cb',12,seq('C3:e r:e r:q')+tri('C3:e Bb2:e Ab2:e')+seq('F2:e r:s F2:s'))
put('va',13,tri('G3:e r:e G4:s G4:s:ss')+tri('G4:e A4:e Bb4:e')+tri('A4:e Bb4:e G4:e')+tri('F4:e E4:e F4:e:se'))
for p in ('vc','cb'):put(p,13,tri('C3:e r:e C3:s C3:s')+tri('C3:e r:e C3:e')+tri('C3:e C3:e C3:e')+tri('C3:e C3:e C3:e'))
# ---- 原录入段：03_extend_17.py ----
# Source PDF p.61, bars14–17.
SYSTEMS.add(14)
for p,low,high in [('fl','G5','G6'),('ob','G4','G5'),('cl','A4','A5')]:
 es=seq(f'{low}:e:se r:e {high}:h.:ts');es[-1]['trill']=True;put(p,14,es)
 for m in (15,16):
  es=seq(f'{high}:w:te:ts');es[0]['trill']=True;put(p,m,es)
 put(p,17,f'{high}:w:te');words(p,17,'no trill')
for p in ('bs','hn12','hn34','tb','bt','tu'):
 for m in (14,15):put(p,m,data[p][m-4][1])
for p,n in [('bs','C2+C3'),('hn12','C5+E5'),('hn34','A4+E5'),('tb','F3+A3'),('bt','C3'),('tu','C2')]:put(p,16,f'{n}:h.:ts {n}:e:te r:s {n}:s')
for p,ns in [('tr1',['D6','C6','B5']),('tr23',['F#5+A5','E5+G5','D5+G5'])]:
 for m,n in zip(range(14,17),ns):put(p,m,f'{n}:h.:ts {n}:e:te r:s {n}:s')
for p,n in [('bs','C2+C3'),('hn12','B4+D5'),('hn34','G4+D5'),('tr1','A5'),('tr23','D5+F#5'),('tb','E3+G3'),('bt','C3'),('tu','C2')]:
 put(p,17,f'{n}:w');wedge(p,17,'diminuendo');wedge(p,17,'stop',16)
for p in ('ti','cy'):put(p,14,data[p][10][1])
put('bd',14,'u:q:te:ls r:q r:h');wedge('bd',14,'stop');dynamics('bd',14,'f')
for st in (1,2):put('hp',15,data['hp'][11][st],st)
for m,n in [(14,'G3+C4+E4'),(15,'F3+Bb3+D4'),(16,'F3+A3+C4'),(17,'E3+G3+C4')]:
 put('pf',m,n+':w');put('pf',m,'C1+C2:w'+(':ts' if m<17 else '')+(':te' if m>14 else ''),2)
dynamics('pf',14,'f')
put('gt',14,'slash:w:ls');direction('gt',14,'harmony','C')
for p,o in [('v1',5),('v2',4)]:
 put(p,14,seq(f'G{o}:q.')+tri(f'G{o}:s:ss A{o}:s Bb{o}:s')+seq(f'C{o+1}:h:tr:ts'))
 put(p,15,f'C{o+1}:h.:tr:te:se Bb{o+1}:e.:ss F{o+1}:t D{o+1}:t')
 put(p,16,seq(f'C{o+1}:h:se')+quint(f'C{o+1}:s:ss D{o+1}:s E{o+1}:s F{o+1}:s G{o+1}:s')+seq(f'A{o+1}:e:se r:s A{o+1}:s'))
 put(p,17,f'G{o+1}:w');wedge(p,17,'diminuendo');wedge(p,17,'stop',16)
put('va',14,tri('E4:e:ss D4:e C4:e:ts')+seq('C4:h.:te:se'))
put('va',15,tri('C4:e:ss D4:e C4:e')+tri('D4:e C4:e D4:e')+tri('F4:e E4:e F4:e:se')+seq('G4:q:ts:ss'))
put('va',16,tri('G4:e:te F4:e E4:e')+seq('C4:q:se')+quint('C4:s:ss D4:s E4:s F4:s G4:s')+seq('A4:e:se r:s A4:s'))
put('va',17,'G4:w');wedge('va',17,'diminuendo');wedge('va',17,'stop',16)
for p in ('vc','cb'):
 for m in (14,15,16):put(p,m,seq('C3:e r:e')+tri('r:e r:e C3:s C3:s')+tri('C3:e r:e C3:e')+seq('r:q'))
 put(p,17,'C3:w');wedge(p,17,'diminuendo');wedge(p,17,'stop',16)
# ---- 结束：03_extend_17.py ----

# ---- 原录入段：03_extend_34.py ----
# Source PDF p.62, measures18–34.
SYSTEMS.update({18,23,29});TIME_CHANGES.update({22:(6,4),23:(4,4)});KEY_CHANGES[23]=-3;TEMPOS[22]=157;REHEARSALS[23]='C';words('fl',21,'rit.')
for p,o in [('bs',3),('va',3),('vc',3)]:
 put(p,18,seq(f'F{o}:q:ts:ss')+tri(f'F{o}:e:te E{o}:e F{o}:e')+seq(f'G{o}:h:se'))
 put(p,19,seq(f'G#{o}:q:ts:ss')+tri(f'G#{o}:e:te F#{o}:e G#{o}:e')+seq(f'A#{o}:h:se'))
 dynamics(p,18,'mf')
words('bs',18,'1.');putv('bs',19,2,'r:h C#3:h')
words('vc',18,'div.');putv('vc',18,2,'Ab2:h:ss Bb2:h:se');putv('vc',19,2,'B2:h:ss C#3:h:se')
for p in ('hn12','hn34'):
 put(p,20,seq('r:h D#4+D#5:q:ts')+tri('D#4+D#5:e:te C#4+C#5:e D#4+D#5:e'));put(p,21,'E4+E5:h F#4+F#5:h');dynamics(p,20,'mf',8)
put('tr1',20,seq('C#5:q:ss:ts')+tri('C#5:e:te B4:e C#5:e')+seq('D#5:h:se'))
put('tr23',20,seq('G#4:q:ss:ts')+tri('G#4:e:te F#4:e G#4:e')+seq('F#4:h:se'));words('tr23',20,'2.')
put('tr1',21,seq('E5:q:ts:ss')+tri('E5:e:te D5:e E5:e')+seq('F#5:q:se')+tri('F#5:e F#5:e F#5:e'))
put('tr23',21,seq('B4:q:ts:ss')+tri('B4:e:te A4:e B4:e')+seq('A4:q:se')+tri('A4:e A4:e A4:e'))
put('tb',20,'F#3+B3:h G#3+C#4:h');put('tb',21,'A3+D4:h B3+E4:h')
put('bt',20,'B2:h C#3:h');put('bt',21,'D3:h E3:h')
put('tu',20,'D2:h E2:h');put('tu',21,'F2:h G2:h')
for p in ('tr1','tr23','tb','bt','tu'):dynamics(p,20,'mf')
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu'):wedge(p,21,'crescendo');wedge(p,22,'stop')
for p,n in [('hn12','G#4+E5'),('hn34','E4+B4'),('tr1','F#5'),('tr23','B4+D#5'),('tb','A3+C#4'),('bt','E3'),('tu','A2')]:put(p,22,n+':w.');dynamics(p,22,'f');wedge(p,22,'stop')
put('bd',21,'u:w:tr:ts');dynamics('bd',21,'mp');wedge('bd',21,'crescendo')
put('bd',22,'u:q:te:ls r:q r:q r:h.');dynamics('bd',22,'f');wedge('bd',22,'stop')
put('v1',18,'C4:h:ss F4:h:se');put('v2',18,'C4:h:ss Bb3:h:se');put('cb',18,'Ab2:h:ss Bb2:h:se')
for p in ('v1','v2','cb'):dynamics(p,18,'mf')
put('v1',19,'E4:h:ss F#4:q C#5:q:se');put('v2',19,'C#4:h F#4:h:ts');put('cb',19,'B2:h:ss C#3:h:se')
put('v1',20,'B4:h C#5:s:ss E4:s E4:s C#5:s:se C#5:s:ss E5:s:se E5:s:ss A5:s:se')
put('v2',20,'F#4:h:te E4:s:ss A3:s:se A3:s:ss C#4:s:se C#4:s:ss E4:s:se E4:s:ss A4:s:se')
put('va',20,'B3:h G#3:h')
for p in ('vc','cb'):put(p,20,'D3:h E3:h');put(p,21,'F3:h G3:h')
put('v1',21,'D5+D6:h A5+A6:h');put('v2',21,'D4:h E4:h');put('va',21,'A3:h B3:h')
for p,n in [('v1','E5+E6'),('v2','A4'),('va','C#4'),('vc','A2'),('cb','A2')]:
 put(p,22,n+':w.:tr');dynamics(p,22,'f');wedge(p,20,'crescendo');wedge(p,22,'stop')
# Guitar entry, then the explicitly repeated accompaniment.
put('gt',23,'C5:e:st r:e Bb4:e:st r:e G4:s:ss Gb4:s Eb4:e:st:se C4:e:ss Bb3:e:st:se');words('gt',23,'N.C.');words('gt',23,'crunch')
for m in (24,25,26):put('gt',m,' '.join(['slash:e slash:s slash:s']*4))
# refine_musicxml adds invisible X-head playback notes for these muted strokes;
# the visible source slashes and the manually read rhythm remain unchanged.
words('gt',24,'Mute');words('gt',24,'cutting (wah)')
for m in range(27,35):put('gt',m,'slash:q slash:q slash:q slash:q')
for m,c in [(27,'C5'),(30,'F5'),(31,'C5')]:direction('gt',m,'harmony',c)
for m in (27,28,29,31,32,33):
 put('bs',m,'C2+C3:e:ss Eb2+Eb3:e:st:se r:e F2+F3:e:st r:e G2+G3:q.')
 for p in ('vc','cb'):put(p,m,'C3:e:ss Eb3:e:st:se r:e F3:e:st r:e G3:q.')
for m in (30,34):
 put('bs',m,'F2+F3:e:st r:e F2+F3:e:ss Eb2+Eb3:e:se F2+F3:e:ss Eb2+Eb3:e:se C2+C3:q')
 for p in ('vc','cb'):put(p,m,'F3:e:st r:e F3:e:ss Eb3:e:se F3:e:ss Eb3:e:se C3:q')
for p in ('bs','vc','cb'):dynamics(p,27,'f')
es=seq('F3:e r:e F3:e:ten Eb3:e:st F3:e:ten Eb3:e:st G3:s:ss F#3:s G3:e:st:se');es[0]['art']='scoop';es[0]['articulations']=['scoop'];put('tb',34,es);words('tb',34,'a2');dynamics('tb',34,'mf')
for p,n in [('v1','F4'),('v2','F4'),('va','F3')]:
 put(p,34,f'r:h r:q r:e {n}:s:ss {n[0]}#{n[1:]}:s');dynamics(p,34,'mf',14)
# ---- 结束：03_extend_34.py ----

# ---- 原录入段：03_extend_40.py ----
# Source PDF p.63.
SYSTEMS.add(35)
for m in range(35,41):
 src=30 if m==38 else 27
 for p in ('bs','vc','cb'):put(p,m,data[p][src][1])
 put('bt',m,data['vc'][src][1])
 put('tu',m,'F2:e:st r:e F2:e:ss Eb2:e:se F2:e:ss Eb2:e:se C2:q' if m==38 else 'C2:e:ss Eb2:e:st:se r:e F2:e:st r:e G2:q.')
 put('cl',m,'G4:e:st r:e G4:e:ss F4:e:se G4:e:ss F4:e:se D4:q' if m==38 else 'D4:e:ss F4:e:st:se r:e G4:e:st r:e A4:q.')
 put('gt',m,'slash:q slash:q slash:q slash:q')
for m,c in [(35,'C5'),(38,'F5'),(39,'C5')]:direction('gt',m,'harmony',c)
for p,d in [('cl','f'),('bs','f'),('bt','mf'),('tu','mf')]:dynamics(p,35,d)
words('cl',35,'a2')
for m in (35,36,37):
 es=seq('r:h r:q G3+C4:s:ss F#3+B3:s G3+C4:e:st:se');es[2]['art']='falloff';es[2]['articulations']=['falloff'];put('tb',m,es)
dynamics('tb',35,'mf',12)
put('tb',38,'r:e C4+G4:e:st r:e Bb3+G4:e:ten C4+F4:e:ten Bb3+Eb4:e:st G3+C4:e:st F3+Bb3:s:ss F#3+B3:s:se')
put('tb',39,'G3+C4:e r:e r:q r:q G3+C4:s:ss F#3+B3:s G3+C4:e:st:se')
put('tb',40,'C3+C4:e:ten Eb3+Eb4:e:st r:e F3+F4:e:st r:e G3+G4:q.:ten')
for p,n,gr in [('tr1','A5','F#5:s:gr G5:s:gr G#5:s:gr'),('tr23','A4+A5','F#4+F#5:s:gr G4+G5:s:gr G#4+G#5:s:gr')]:
 put(p,40,gr+' '+n+':w');dynamics(p,40,'sfp');wedge(p,40,'crescendo');wedge(p,40,'stop',16);dynamics(p,40,'f',16)
for p,o,high in [('v1',4,6),('v2',4,5),('va',3,4)]:
 for m in (35,36,37):put(p,m,f'G{o}:w:ts'+(':te' if m>35 else ':se'))
 put(p,38,f'G{o}:h.:te Eb{high}:s:ss E{high}:s F{high}:s F#{high}:s')
 put(p,39,f'G{high}:w:ts:se');put(p,40,f'G{high}:w:te')
for p in ('cl','bs','tb','bt','tu','v1','v2','va','vc','cb'):
 wedge(p,39,'crescendo');wedge(p,40,'stop',16);dynamics(p,40,'f',16)
# ---- 结束：03_extend_40.py ----

# ---- 原录入段：03_extend_47.py ----
# Source p.64 starts with a three-measure rest (41–43), followed by44–47.
SYSTEMS.add(41);TEMPOS[44]=158;REHEARSALS[45]='D'
for p,ns in [('bs',['C3+C4','Bb2+Bb3','G2+G3','Gb2+Gb3','Eb2+Eb3','C2+C3','Bb1+Bb2']),('bt',['C4','Bb3','G3','Gb3','Eb3','C3','Bb2']),('tu',['C3','Bb2','G2','Gb2','Eb2','C2','Bb1']),('vc',['C4','Bb3','G3','Gb3','Eb3','C3','Bb2']),('cb',['C4','Bb3','G3','Gb3','Eb3','C3','Bb2']),('gt',['C5','Bb4','G4','Gb4','Eb4','C4','Bb3'])]:
 a,b,c,d,e,f,g=ns;es=seq(f'{a}:e:st r:e {b}:e:st r:e {c}:s:ss {d}:s {e}:e:st:se {f}:e:ss {g}:e:st:se');es[0]['articulations'].append('scoop');put(p,44,es)
 if p!='gt':dynamics(p,44,'f')
words('gt',44,'crunch')
for p,o in [('v1',5),('v2',4),('va',4)]:
 put(p,44,seq('r:h r:q')+sept(f'C{o}:s:ss D{o}:s Eb{o}:s F{o}:s G{o}:s Ab{o}:s Bb{o}:s:se'));dynamics(p,44,'f',12)
for p,n in [('bs','C2+C3'),('bt','C3'),('tu','C2'),('v1','C6'),('v2','C5'),('va','C5'),('vc','C3'),('cb','C3')]:
 es=seq(f'{n}:e:acc r:e r:q r:h')
 if p in ('v1','v2','va'):es[0]['articulations'].append('falloff')
 put(p,45,es)
put('tr1',45,'r:q D6:e:acc r:e C6:e:acc r:e A5:e G5:e:acc:ts');data['tr1'][45][1][1]['articulations'].append('scoop');dynamics('tr1',45,'f',4)
put('tr23',45,'r:q D5:e:acc r:e C5:e:acc r:e A4:e G4:e:acc:ts');dynamics('tr23',45,'f',4);words('tr23',45,'a2',4)
put('tr1',46,'G5:e:te Ab5:e:st G5:e:ten F5:e:st G5:e:ten A5:e:st r:q')
put('tr23',46,'G4:e:te Ab4:e:st G4:e:ten F4:e:st G4:e:ten A4:e:st r:e D4:e:acc:ts')
put('tr23',47,'D4:e:te D4:e:ss F4:e:se r:e G4:e r:e F4:e r:e')
put('tb',45,'C4+G4:e:ten C4+G4:e:st r:q r:q r:e C4+A4:e:acc:ts');dynamics('tb',45,'f')
put('tb',46,'C4+A4:e:te C4+Ab4:e:st C4+A4:e:ten r:e A4:e:ten Bb3+G4:e:st A3+F4:e:st G3+C4:e:acc:ts')
es=seq('G3+C4:e:te r:e r:q r:h');es[0]['art']='falloff';es[0]['articulations']=['falloff'];put('tb',47,es)
for p in ('ti','bd','cy'):put(p,45,data[p][10][1])
put('gt',45,'C4:e C4:e r:e C4:e r:e G3:e Bb3:e B3:e');direction('gt',45,'harmony','C5')
for m in (46,47):put('gt',m,'slash:q slash:q slash:q slash:q')
words('gt',46,'simile')
for p,ns in [('v1',['A5','G5','F5','C5']),('v2',['A4','G4','F4','C4']),('va',['C4','Bb3','A3','G3']),('vc',['A3','G3','F3','C3'])]:
 a,b,c,d=ns;put(p,46,f'r:h {a}:e:ten {b}:e:st {c}:e:st {d}:e:st')
# ---- 结束：03_extend_47.py ----

# ---- 原录入段：03_extend_65.py ----
# Source PDF p.65: 48–56; three-bar rest57–59; vocal entry60–65.
SYSTEMS.update({48,53,60});REHEARSALS[60]='E'
put('tr1',48,'r:h r:q r:e D5:e:acc:ts')
put('tr23',48,'G4:e:ss G#4:e A4:e:se C5:e:acc r:e C5:e:acc r:e D5:e:acc:ts')
put('tr1',49,'D5:e:te D5:e:st D6:e:acc r:e C6:e:acc r:e A5:e G5:e:acc:ts')
put('tr23',49,'D5:e:te D5:e:st D5:e:acc r:e C5:e:acc r:e A4:e G4:e:acc:ts')
put('tr1',50,'G5:e:te Ab5:e:st G5:e:ten F5:e:st G5:e:ten A5:e:st r:q')
put('tr23',50,'G4:e:te Ab4:e:st G4:e:ten F4:e:st G4:e:ten A4:e:st r:q')
for p,o in [('tr1',5),('tr23',4)]:
 put(p,51,f'r:h r:e F{o}:s:ss G{o}:s A{o}:s Bb{o}:s C{o+1}:e:acc:ts')
 put(p,52,f'C{o+1}:e:te Bb{o}:e:se C{o+1}:e r:e '+(f'G{o}:e:acc r:e A{o}:e:acc r:e' if p=='tr1' else f'F{o}:e:acc r:e G{o}:e:acc r:e'))
put('tb',48,'r:q r:e D4+G4:e:acc r:e D4+G4:e:acc r:e C4+Eb4:e:acc:ts')
put('tb',49,'C4+Eb4:e:te C4+Eb4:e:st C3+C4:e:acc r:e Bb2+Bb3:e:acc r:e G3:e A3+C4:e:acc:ts')
put('tb',50,'A3+C4:e:te Bb3+C4:e:st A3+D4:e:ten G3+C4:e:st A3+D4:e:ten Bb3+Eb4:e:st r:e C4+Bb4:e:acc:ts:ss')
put('tb',51,'C4+Bb4:e:te C4+G4:e:se C4+Bb4:e r:e A3+F4:e:ten A3+Eb4:e:st r:e Bb3+G4:e:acc:ts')
put('tb',52,'Bb3+G4:e:te Bb3+G4:e Bb3+G4:e r:e Bb3+F4:e:acc r:e Bb3+G4:e:acc r:e')
for p in ('ti','bd','cy'):put(p,49,data[p][10][1])
for m in (48,49,51,52):put('gt',m,'slash:q slash:q slash:q slash:q')
put('gt',50,'slash:q slash:q slash:q slash:e slash:e:ts');put('gt',51,'slash:q:te slash:q slash:q slash:e slash:e:ts');put('gt',52,'slash:q:te slash:q slash:q slash:q')
direction('gt',50,'harmony','Abmaj7',14);direction('gt',51,'harmony','Gm7/Bb',14)
for p,o in [('v1',6),('v2',5),('va',4)]:put(p,48,f'r:h F{o}:s:ss F#{o}:s G{o}:e:st:se F{o}:s:ss F#{o}:s G{o}:e:st:se')
for p,ns in [('v1',['G5','G#5','A5','Bb5']),('v2',['E5','F5','F#5','G5']),('va',['G4','G#4','A4','Bb4']),('vc',['D4','D#4','E4','F4'])]:
 a,b,c,d=ns;put(p,50,seq('r:h r:q')+tri(f'{a}:s:ss {b}:s {c}:s')+seq(f'{d}:e:se:ts'))
put('v1',51,'Bb5:h.:te:ts Bb5:e:te D6:e:ts');put('v2',51,'G5:h.:te:ts G5:e:te F5:e:ts')
put('va',51,'Bb4:h:te:ts Bb4:e:te Eb4:s:ss F4:s G4:s Ab4:s Bb4:e:se:ts')
put('vc',51,'F4:h:te:ts F4:e:te Eb3:s:ss F3:s G3:s Ab3:s Bb3:e:se:ts')
put('v1',52,seq('D6:q.:te')+tri('Eb6:s:ss F6:s F#6:s')+seq('G6:h:se'))
put('v2',52,seq('F5:q.:te')+tri('G5:s:ss Ab5:s A5:s')+seq('Bb5:h:se'))
put('va',52,seq('Bb4:q.:te')+tri('Bb4:s:ss C5:s C#5:s')+seq('D5:h:se'))
put('vc',52,'Bb3:w:te')
# Rising bass and full-orchestra turnaround.
put('bs',53,'C3+C4:e:ss Bb2+Bb3:e:st:se r:e G2+G3:e:st r:e Gb2+Gb3:e:st r:e F2+F3:e:ts')
put('bs',54,'F2+F3:e:te Eb2+Eb3:e:st F2+F3:e:ss Eb2+Eb3:e:st:se F2+F3:e:ss G2+G3:e:st:se r:q');dynamics('bs',53,'f')
for p in ('vc','cb'):
 put(p,53,'C4:e:ss Bb3:e:st:se r:e G3:e:st r:e Gb3:e:st r:e F3:e:ts')
 put(p,54,'F3:e:te Eb3:e:st F3:e:ss Eb3:e:st:se F3:e:ss G3:e:st:se '+('G3:s:acc:ss F3:s Eb3:s D3:s:se' if p=='vc' else 'r:q'))
dynamics('cb',53,'f')
put('gt',53,'C5:e Cb5:e r:e G4:e r:e Gb4:e r:e F4:e:ts')
put('gt',54,'F4:e:te Eb4:e F4:e Eb4:e F4:e G4:e r:q')
for p,o in [('v1',5),('v2',4),('va',4)]:put(p,54,f'r:h r:q G{o}:s:acc:ss F{o}:s Eb{o}:s D{o}:s:se')
for p,ns in [('bs',['C2+C3','Eb2+Eb3','F2+F3','G2+G3','Bb2+Bb3','B2+B3','C3+C4']),('tr1',['D5','F5','G5','A5','C6','C#6','D6']),('tr23',['D4','F4','G4','A4','C5','C#5','D5']),('tb',['C3+C4','Eb3+Eb4','F3+F4','G3+G4','Bb3+Bb4','B3+B4','C4+C5']),('bt',['C3','Eb3','F3','G3','Bb3','B3','C4']),('tu',['C2','Eb2','F2','G2','Bb2','B2','C3']),('v1',['C5','Eb5','F5','G5','Bb5','B5','C6']),('v2',['C4','Eb4','F4','G4','Bb4','B4','C5']),('va',['C4','Eb4','F4','G4','Bb4','B4','C5']),('vc',['C3','Eb3','F3','G3','Bb3','B3','C4']),('cb',['C3','Eb3','F3','G3','Bb3','B3','C4']),('gt',['C4','Eb4','F4','G4','Bb4','B4','C5'])]:
 a,b,c,d,e,f,g=ns
 put(p,55,f'{a}:e:ten {b}:e:st r:e {c}:e:st r:e {d}:e:st r:e {e}:e:ten:ts')
 put(p,56,f'{e}:e:te {d}:e:st {e}:e:ss {f}:e {g}:e:acc:st:se {g}:e:acc:st r:q')
 if p in ('tr1','tr23','tb','bt','tu'):dynamics(p,55,'f')
put('ti',56,'r:h C3:e C3:e r:q');dynamics('ti',56,'f',8)
# Measures57–59 are the printed three-bar all-orchestra rest.
put('gt',60,'C4:e C4:e r:e C4:e r:e G3:e Bb3:e B3:e');direction('gt',60,'harmony','C5')
for m in range(61,66):put('gt',m,'slash:q slash:q slash:q slash:q')
words('gt',61,'simile');direction('gt',64,'harmony','F5')
for p in ('vc','cb'):
 for m,last in [(60,'Bb2:e:ss B2:e:se'),(61,'Ab2:e:ss A2:e:se'),(62,'Bb2:e:ss B2:e:se'),(63,'Ab2:e:ss C3:e:se')]:put(p,m,'C3:e:ten C3:e:st r:e C3:e:st r:e G2:e:st '+last)
 for m in (64,65):put(p,m,'F3:e:ten F3:e:st r:e F3:e:st r:e C3:e:st Eb3:e:ss C3:e:se')
 dynamics(p,60,'f')
def s3_vocal(m,s,ls):put('vo',m,s);lyrics('vo',m,ls)
s3_vocal(60,'C4:q Eb4:e Eb4:e F4:e F4:e F#4:e F#4:e',['ハァー','ン','と','し','て','い','ちゃ'])
s3_vocal(61,'G4:e G4:e F#4:e G4:e F4:e Eb4:e C4:e Bb3:e',['だ','ー','め','よ','お','じょ','う','さ'])
s3_vocal(62,'C4:q r:q r:h',['ん'])
s3_vocal(64,'F4:q Ab4:e Ab4:e Bb4:e Bb4:e B4:e B4:e',['ね','こ','も','あ','る','け','ば'])
s3_vocal(65,'C5:q B4:e C5:e:ts C5:e:te Ab4:e Bb4:e Ab4:e',['そ','び','え','ー','る','の','が'])
# ---- 结束：03_extend_65.py ----

# ---- 原录入段：03_extend_75.py ----
# Source PDF p.66, measures66–75.
SYSTEMS.update({66,71});REHEARSALS[68]='F'
for p,ns in [('tr1',['A5','Bb5','A5']),('tr23',['C#5+E5','D5+F5','C#5+E5']),('tb',['G3+D4','A3+Eb4','G3+D4'])]:
 a,b,c=ns;put(p,66,f'r:q {a}:e:acc:st r:e r:e {b}:e:acc:st r:e {c}:e:acc:ts');put(p,67,f'{c}:h:te r:h');dynamics(p,66,'f',4)
for p in ('hn12','hn34'):
 es=seq('r:h r:q D4:q:acc');es[-1]['gliss_start']=True;put(p,68,es);dynamics(p,68,'f',12);words(p,68,'a2',12)
 es=seq('D5:w:acc');es[0]['gliss_stop']=True;put(p,69,es)
for m in (68,69):put('tb',m,'C3+G3:e:st r:e r:e C3+G3:e:st r:h')
dynamics('tb',68,'mf')
put('tb',70,'E3+G3:e:st r:e r:e E3+G3:e:st r:q r:e E3+G3:e:st')
for p in ('tr1','tr23'):put(p,70,'D4:e:ten D4:e:st F4:e:ten F4:e:st G4:e:ten G4:e:st A4:e:ten A4:e:st');dynamics(p,70,'mf')
words('tr23',70,'a2')
put('gt',66,'r:q slash:q r:e slash:e r:e slash:e:ts')
for off,c in [(4,'G7'),(10,'Ab7'),(14,'G7')]:direction('gt',66,'harmony',c,off)
put('gt',67,'slash:q:te slash:q slash:q slash:q')
for m in (68,69,70,71,72,74):put('gt',m,'slash:q slash:q slash:q slash:q')
direction('gt',68,'harmony','C5');direction('gt',72,'harmony','F')
s3_vocal(66,'G4:q G4:q Ab4:e Ab4:q G4:e:ts',['ハ','ー','ド','ル','ね'])
s3_vocal(67,'G4:h.:te r:q',['ー'])
s3_vocal(68,'C4:q Eb4:e Eb4:e F4:e F4:e F#4:e F#4:e',['え','ん','じゃ','た','る','も','の'])
s3_vocal(69,'G4:e G4:e F#4:e G4:e F4:e Eb4:e C4:e Bb3:e',['ぜ','ん','りょ','く','お','じょ','う','さ'])
s3_vocal(70,'C4:q r:q r:h',['ん'])
for p in ('vc','cb'):
 put(p,66,'G2:q:st G2:q:acc G2:e:st Ab2:e:acc r:e G2:e:ts')
 put(p,67,'G2:e:te G2:e:st G2:e:st G2:e:st G2:h:tr')
for p,o,target in [('v1',6,'C6'),('v2',5,'C5'),('va',4,'C4')]:
 put(p,67,f'r:h G{o}:s:ss Ab{o}:s G{o}:s F{o}:s Eb{o}:s F{o}:s Eb{o}:s D{o}:s:se');dynamics(p,67,'f',8)
 put(p,68,target+':w:ts');put(p,69,target+':w:te')
put('vc',68,'C4:w:ts');put('vc',69,'C4:w:te')
for p,o in [('v1',4),('v2',4),('va',3),('vc',3),('cb',3)]:put(p,70,f'C{o}:e:ten C{o}:e:st Eb{o}:e:ten Eb{o}:e:st F{o}:e:ten F{o}:e:st G{o}:e:ten G{o}:e:st')
dynamics('cb',70,'f')
# Second system.
put('tr1',71,'G4:e:ten G4:e:st F4:e:ten C5:s:ss D5:s:se F5:e:ten D5:e:st G5:e:ten F5:e:st')
put('tr23',71,'G4:e:ten G4:e:st F4:e:ten D4:s:ss E4:s:se F4:e:ten D4:e:st G4:e:ten F4:e:st')
put('tb',71,'r:e E3+G3:e:ten E3+G3:e:st r:e r:q r:e E3+C4:e:ten')
put('tb',72,'F3+C4:e:st r:e r:e E3+C4:e:ten F3+C4:e:st r:e r:e F3+C4:e:ten')
for p,a,b in [('tr1','A5','A5'),('tr23','C#5+E5','D5+F5'),('tb','G3+B3','G3+C4')]:
 put(p,73,f'{a}:q:acc {a}:e:acc:st r:e r:e {a}:e:acc:st r:e {b}:e:acc:ts');put(p,74,b+':w:te:ts');put(p,75,f'{b}:e:te:st r:e r:q r:h');dynamics(p,73,'f')
for p,o in [('bt',2),('tu',1)]:
 put(p,73,f'G{o}:q:acc:st G{o}:e:acc:st r:e Bb{o}:e:acc:st B{o}:e:acc:st r:e C{o+1}:e:acc:ts');put(p,74,f'C{o+1}:w:te');dynamics(p,73,'f')
put('ti',73,'G2:q G2:q r:q r:e C3:e:tr:ts');dynamics('ti',73,'f');dynamics('ti',73,'sfp',14);wedge('ti',73,'crescendo',14)
put('ti',74,'C3:w:tr:te');put('ti',75,'C3:q:acc r:q r:h');wedge('ti',75,'stop');dynamics('ti',75,'f')
put('gt',73,'slash:q slash:q r:e slash:e r:e slash:e:ts');direction('gt',73,'harmony','G7');direction('gt',73,'harmony','C5',14)
put('gt',74,'slash:q:te slash:q slash:q slash:q');put('gt',75,'slash:q r:q r:h')
s3_vocal(71,'r:h r:q r:e Eb4:e',['に'])
s3_vocal(72,'F4:q r:e Eb4:e F4:q r:e F4:e',['ばん','に','ばん','に'])
s3_vocal(73,'G4:q G4:e r:e Bb4:e B4:e r:e C5:e:ts',['ばん','じゃ','いや','で','しょ'])
s3_vocal(74,'C5:w:te',['ー'])
put('v1',71,'F4:e:ten F4:e:st Eb4:e:ten Bb4:s:ss C5:s:se Eb5:e:ten C5:e:st F5:e:ten Eb5:e:st')
put('v2',71,'F4:e:ten F4:e:st Eb4:e:ten Bb3:s:ss C4:s:se Eb4:e:ten C4:e:st F4:e:ten Eb4:e:st')
for p in ('va','vc','cb'):put(p,71,'F3:e:ten F3:e:st Eb3:e:ten Eb3:e:st C3:e:st r:e r:q')
for p,o,n in [('v1',5,'F5'),('v2',4,'F4'),('va',4,'C4'),('vc',3,'C3')]:
 put(p,72,f'{n}:h C{o}:s:ss D{o}:s Eb{o}:s F{o}:s G{o}:s Ab{o}:s Bb{o}:s C{o+1}:s:se');wedge(p,72,'crescendo',8);wedge(p,73,'stop')
for p,a,b,c,d in [('v1','D6','Bb5','B5','C6'),('v2','D5','Bb4','B4','C5'),('va','B4','Bb3','B3','Eb4'),('vc','G3','Bb2','B2','C3')]:
 put(p,73,f'{a}:q:acc {a}:e:acc:st r:e {b}:e:acc {c}:e:acc:st r:e {d}:e:acc:ts')
for p,o,n in [('v1',6,'C6'),('v2',5,'C5'),('va',4,'Eb4'),('vc',3,'C3')]:
 put(p,74,f'{n}:h:te G{o}:s:ss Ab{o}:s G{o}:s F{o}:s Eb{o}:s F{o}:s Eb{o}:s D{o}:s')
for p,n,run in [('v1','C6','C5:s:ss D5:s Eb5:s F5:s G5:s:se'),('v2','C5','C4:s:ss D4:s Eb4:s F4:s G4:s:se'),('va','C4','G3:s:ss Ab3:s Bb3:s C4:s D4:s:se')]:
 put(p,75,seq(f'{n}:e:st:se r:e r:q r:q')+quint(run));dynamics(p,75,'mf',12)
put('vc',75,'C3:e:st:se r:e r:q r:h')
put('cb',73,'G2:q:acc:st G2:e:acc:st r:e Bb2:e:acc:st B2:e:acc:st r:e C3:e:acc:ts');put('cb',74,'C3:w:te');put('cb',75,'C3:e:st r:e r:q r:h')
put('fl',75,seq('r:h r:q')+quint('C5:s:ss D5:s Eb5:s F5:s G5:s:se'));words('fl',75,'a2',12);dynamics('fl',75,'mf',12)
# ---- 结束：03_extend_75.py ----

# ---- 原录入段：03_extend_80.py ----
# Source PDF p.67, measures76–80.
SYSTEMS.add(76);REHEARSALS[76]='G'
for p in ('fl','v1'):
 put(p,76,'Ab5:h.:ss Eb5:q:se');put(p,77,'D5:w')
 put(p,78,'r:q Bb4:q:ss Bb5:q G5:q:se');put(p,79,'E5:h:ss F5:q G5:q:se')
put('fl',80,'C5+C6:h.:ss Bb4+Bb5:e C5+C6:e:se');put('v1',80,'C5:h.:ss Bb4:e C5:e:se')
for p,ns in [('ob',['Eb4+Ab4','Ab4+C5','C5+Eb5','Bb4+D5','C5+Eb5','Db5+Fb5','D5+F5','Eb5+G5']),('cl',['F3+Bb3','Bb3+D4','D4+F4','C4+E4','D4+F4','Eb4+Gb4','E4+G4','F4+A4']),('hn12',['Bb3+Eb4','Eb4+G4','G4+Bb4','F4+A4','G4+Bb4','Ab4+Cb5','A4+C5','Bb4+D5']),('hn34',['Bb3+Eb4','Eb4+G4','G4+Bb4','F4+A4','G4+Bb4','Ab4+Cb5','A4+C5','Bb4+D5'])]:
 a,b,c,d,e,f,g,h=ns
 put(p,76,f'r:q {a}:q:ss {b}:q {c}:q');dynamics(p,76,'mf',4)
 put(p,77,f'{d}:q. {e}:s {f}:s {g}:h');put(p,78,f'{h}:w:se')
for p,ns,end in [('ob',['C5+E5','E5+G5','G5+Bb5','Bb5+Db6','E5+C6'],'F5+Ab5'),('cl',['D4+F#4','F#4+A4','A4+C5','C5+Eb5','F#4+D5'],'G4+Bb4'),('hn12',['G4+B4','B4+D5','D5+F5','F5+Ab5','B4+G5'],'C5+Eb5'),('hn34',['G4+B4','B4+D5','D5+F5','F5+Ab5','B4+G5'],'C5+Eb5')]:
 a,b,c,d,e=ns;put(p,79,tri(f'r:q {a}:q:ss {b}:q')+tri(f'{c}:q {d}:q {e}:q'));put(p,80,end+':w:se')
for m,s in [(76,'F2:h F2:h'),(77,'Bb1+Bb2:h Bb1+Bb2:h'),(78,'G2+Eb3:h Eb2+Eb3:h'),(79,'C2+C3:h C2+C3:h'),(80,'F2+C3:h F2+C3:h')]:put('bs',m,s)
dynamics('bs',76,'mf')
put('sn',76,'u:w:ls');words('sn',76,'Wind Chimes');dynamics('sn',76,'mf');PERCUSSION_MIDI_CHANGES['sn',76]=85
put('xy',78,'r:q Bb3:q Bb4:q G4:q');words('xy',78,'Glockenspiel',4);dynamics('xy',78,'mf',4)
put('xy',79,'E4:h F4:q G4:q')
put('hp',77,[{'forward':True,'dur':Fraction(16)}])
put('hp',77,seq('r:h Ab3:t Bb3:t C4:t D#4:t Eb4:t F4:t G4:t')+[{'forward':True,'dur':Fraction(9,2)}],2);words('hp',77,'gliss. ↑',Fraction(23,2));dynamics('hp',77,'f',8,2)
put('hp',78,'Bb5:e r:e r:q r:h')
for m,c in [(76,'Ab'),(77,'Bb'),(78,'Eb'),(79,'C7'),(80,'Fm7')]:
 put('pf',m,'slash:w');put('pf',m,[{'forward':True,'dur':Fraction(16)}],2);direction('pf',m,'harmony',c)
 put('gt',m,'slash:q slash:q slash:q slash:q');direction('gt',m,'harmony',c)
words('pf',76,'Backing')
s3_vocal(76,'r:q r:e Ab4:e Ab4:e. G4:s:ts G4:e:te F4:e',['な','に','も','ー','か'])
s3_vocal(77,'D4:q r:q Bb4:q F4:q',['も','す','て'])
s3_vocal(78,'Ab4:q. G4:e G4:h:ts',['た','の','よ'])
s3_vocal(79,'G4:w:te',['ー'])
s3_vocal(80,'r:q C4:e C4:e D4:e Eb4:e:ts Eb4:q:te',['は','れ','ぶ','たい','ー'])
put('v2',76,'Ab4:w');put('v2',77,'F4:w');put('v2',78,'r:q Eb4:q:ss G5:q Bb4:q:se');put('v2',79,'Ab4:h:ss G4:h:se');put('v2',80,'Eb4:w')
put('va',76,'Eb4:w');put('va',77,'D4:w');put('va',78,'r:q Bb3:q:ss Bb4:q G4:q:se');put('va',79,'E4:h:ss C4:q Bb3:q:se');put('va',80,'Ab3:w')
for p in ('vc','cb'):
 for m,s in [(76,'Ab2:h Ab2:h'),(77,'Bb2:h Bb2:h'),(78,'G2:h Eb3:h'),(79,'C3:h C3:h'),(80,'F2:h F2:h')]:put(p,m,s)
 dynamics(p,76,'mf')
for p in ('fl','ob','cl','bs','hn12','hn34','v1','v2','va','vc','cb'):wedge(p,80,'crescendo')
# ---- 结束：03_extend_80.py ----

# ---- 原录入段：03_extend_85.py ----
# Source PDF p.68, measures81–85.
SYSTEMS.add(81);REHEARSALS[83]='H'
for p,a,b in [('fl','Eb5+Eb6','Bb4+Bb5'),('ob','Eb5','Bb4'),('cl','F5','C5')]:
 put(p,81,f'{a}:h {a}:e:ten {a}:e:st {b}:e:st {a}:e:st');wedge(p,81,'crescendo');wedge(p,82,'stop')
 if p!='fl':words(p,81,'a2')
for p,a,b in [('fl','G5+G6','Ab5+Ab6'),('ob','G5','Ab5'),('cl','A5','Bb5')]:put(p,82,f'{a}:e:acc:st {b}:q:acc:ten {a}:e:acc:st r:h');dynamics(p,82,'f');wedge(p,82,'stop')
put('bs',81,'G2+G3:h G2+G3:h');wedge('bs',81,'crescendo')
put('bs',82,'G2:e:st r:e D3:e:st G2:e:st r:e G2+G3:q.:acc');words('bs',82,'a2');dynamics('bs',82,'f');wedge('bs',82,'stop')
for p in ('hn12','hn34'):
 es=seq('r:q D4:q:acc D5:h:acc');es[1]['gliss_start']=True;es[2]['gliss_stop']=True;put(p,82,es);dynamics(p,82,'f',4);words(p,82,'a2',4)
for p,a,b in [('tr1','A5','Bb5'),('tr23','C#5+E5','C#5+E5')]:put(p,82,f'{a}:e:acc:st {b}:q:acc:ten {a}:e:acc:ts {a}:h:te');dynamics(p,82,'f')
put('tb',82,'r:q B3+F4:e:st r:e r:e B3+F4:q.:acc');dynamics('tb',82,'f',4)
for p,o in [('bt',2),('tu',1)]:put(p,82,f'G{o}:e:st r:e D{o+1}:e:st G{o}:e:st r:e G{o+1}:q.:acc');dynamics(p,82,'f')
for p,n in [('tr1','D6'),('tr23','F5+A5'),('tb','C4+G4')]:
 es=seq(f'r:q {n}:q:acc r:h');es[1]['articulations'].append('falloff');put(p,83,es)
es=seq('r:h r:q Eb4+G4:e:st C4+Eb4:e:ten:ts');es[-1]['articulations'].append('scoop');put('tb',84,es)
put('tb',85,'C4+Eb4:e:te A3+C4:e:st r:q r:h')
put('ti',82,'G2:e G2:e r:e G2:e r:e G2:q.:tr');dynamics('ti',82,'f');dynamics('ti',82,'mf',10);wedge('ti',82,'crescendo',10)
put('ti',83,'C3:q:acc r:q r:h');dynamics('ti',83,'f');wedge('ti',83,'stop')
for p in ('bd','cy'):put(p,83,data[p][10][1])
for p in ('pf','gt'):
 put(p,81,'slash:w' if p=='pf' else 'slash:q slash:q slash:q slash:q');direction(p,81,'harmony','Eb/G')
 put(p,82,'slash:e slash:q slash:e:ts slash:q:te slash:q')
 for off,c in [(0,'G7'),(2,'Ab'),(6,'G7')]:direction(p,82,'harmony',c,off)
 for m,c in [(83,'Cm7'),(84,'Cm7/Bb'),(85,'F/A')]:put(p,m,'slash:q slash:q slash:q slash:q');direction(p,m,'harmony',c)
for m in range(81,86):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s3_vocal(81,'r:q Eb4:e Eb4:e Eb4:q F4:q',['こ','の','ひ','の'])
s3_vocal(82,'G4:e Ab4:q G4:e:ts G4:h:te',['た','め','に','ー'])
s3_vocal(83,'C4:q C5:q Bb4:q G4:e Eb4:e',['な','ん','ど','で','も'])
s3_vocal(84,'F4:e F4:e F4:e Eb4:e F4:e G4:e r:e C4:e:ts',['う','ち','か','え','す','わ','い'])
s3_vocal(85,'C4:e:te C4:e Eb4:e C4:e Eb4:e F4:e Eb4:e F4:e',['ー','ち','み','り','め','ー','と','る'])
for p,a,b in [('v1','Eb5','Bb4'),('v2','Eb4','Bb3'),('va','Bb3','G3')]:put(p,81,f'{a}:h {a}:e:st {a}:e:st {b}:e:st {a}:e:st');wedge(p,81,'crescendo')
for p in ('vc','cb'):put(p,81,'G3:h G2:h');wedge(p,81,'crescendo')
for p,a,b,run in [('v1','G5','Ab5','B4:s:ss C5:s D5:s Eb5:s F5:s G5:s A5:s B5:s:se'),('v2','G4','Ab4','B3:s:ss C4:s D4:s Eb4:s F4:s G4:s A4:s B4:s:se'),('va','B3','C4','B3:s:ss C4:s D4:s Eb4:s F4:s G4:s A4:s B4:s:se'),('vc','D3','Eb3','D3:s:ss Eb3:s F3:s G3:s A3:s B3:s C4:s D4:s:se')]:
 put(p,82,f'{a}:e:acc:st {b}:q:acc:ten {a}:e:acc:st '+run);dynamics(p,82,'f');wedge(p,82,'stop')
put('cb',82,'G3:e:acc:st r:e r:e G3:e:acc:st r:e G3:q.:acc:ten');dynamics('cb',82,'f');wedge('cb',82,'stop')
for p,a,b,c in [('v1','C6','F6','G6'),('v2','C5','F5','G5'),('va','C5','F5','G5'),('vc','Eb4','Ab4','Bb4')]:
 put(p,83,a+':w:ts');put(p,84,f'{a}:h:te {b}:e:ten {c}:e:st r:e {a}:e:ts');put(p,85,a+':w:te')
# ---- 结束：03_extend_85.py ----

# ---- 原录入段：03_extend_90.py ----
# Manual visual reading of PDF69, first system, m86–90.
SYSTEMS.add(86)
for p,n in [('tr1','D5'),('tr23','G4'),('tb','C4')]:
 put(p,87,f'r:q {n}:h.');dynamics(p,87,'fmp',4);wedge(p,87,'crescendo',4);wedge(p,88,'stop')
words('tb',87,'1.',4)
put('tr1',88,'r:e C5:e:st r:e D5:e:st G5:e:ten A5:e:st r:q')
for p,s in [('tr23','r:e C5:e:st r:e D5:e:st C5:e:ten D5:e:st r:e C5:e:ss'),('tb','r:e Bb3:e:st r:e C4:e:st F4:e:ten G4:e:st r:e Bb4:e:ss')]:
 es=seq(s);es[-1]['articulations']=['scoop'];put(p,88,es)
for p in ('tr1','tr23','tb'):dynamics(p,88,'f');wedge(p,88,'stop')
put('tr1',89,'r:h r:q r:e C6:e:acc:ts')
put('tr23',89,'B4:e A4:e F4:e F#4:e:se G4:e:ten F4:e:st r:e D5+G5:e:acc:ts')
put('tb',89,'A4:e G4:e Eb4:e E4:e:se F4:e:ten Eb4:e:st r:e F4:e:acc:ts')
putv('tb',89,2,'r:q Bb3:e:ss G3:e:se A3:e:ten A3:e:st A2:e:st Ab2:e:acc:ts')
put('tr1',90,'C6:q:te C6:e:acc r:e C6:e:acc G5:s:ss A5:s A#5:s B5:s C6:s C#6:s:se')
put('tr23',90,'D5+G5:q:te D5+G5:e:acc r:e D5+G5:e:acc G4:s:ss A4:s A#4:s B4:s C5:s C#5:s:se');words('tr23',90,'a2',10)
put('tb',90,'F4:q:te F4:e:acc r:e F4:q:acc F4:q:ten')
putv('tb',90,2,'Ab2:q:te Ab2:e:acc r:e Bb3:e:acc r:e Bb3:q:ten')
put('ti',90,'r:h r:e G2:q.:tr');dynamics('ti',90,'mf',10);wedge('ti',90,'crescendo',10)
for p in ('pf','gt'):
 for m in range(86,91):put(p,m,'slash:q slash:q slash:q slash:q')
 for m in (86,90):direction(p,m,'harmony','Ab');direction(p,m,'harmony','Bb',8)
 for m,c in [(87,'Cm7'),(88,'Cm7/Bb'),(89,'F/A')]:direction(p,m,'harmony',c)
for m in range(86,91):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s3_vocal(86,'Gb4:e Gb4:e F4:e Eb4:e F4:e G4:e r:q',['た','か','く','と','ぶ','わ'])
s3_vocal(87,'C4:q C5:q Bb4:q G4:e Eb4:e',['どん','な','た','ま','も'])
s3_vocal(88,'F4:e F4:e F4:e Eb4:e F4:e G4:e r:e Bb4:e:ts',['う','ち','か','え','す','わ','シ'])
s3_vocal(89,'Bb4:e:te G4:e Bb4:e G4:e F4:e Eb4:e r:e Bb4:e:ts',['ーン','ク','ロ','ニ','シ','ティ','か'])
s3_vocal(90,'Bb4:e:te G4:e Bb4:e G4:e F4:e G4:e r:q',['ー','ら','カ','ッ','ト','イン'])
for p,o in [('v1',7),('v2',6),('va',5),('vc',4)]:
 put(p,86,f'C{o}:s:ss B{o-1}:s C{o}:e:st:se B{o-1}:e.:ss A{o-1}:t Ab{o-1}:t:se G{o-1}:s:ss F{o-1}:s G{o-1}:e:st:se F{o-1}:e:ten Eb{o-1}:e:st')
 o-=1
 tail=f'C{o}:e:st r:e C{o}:e:st r:e C{o}:e:st r:e' if p!='vc' else f'C{o}:e:st r:e r:e C{o}:e:st C{o}:e:ten G{o-1}:e:st'
 put(p,87,f'C{o}:e:st G{o-1}:t:ss A{o-1}:t Bb{o-1}:t B{o-1}:t:se '+tail)
 put(p,88,f'r:e Bb{o-1}:e:st r:e C{o}:e:st F{o}:e:ten G{o}:e:st r:q')
put('cb',87,'C4:e:st r:e C4:e:st r:e r:e C4:e:st C4:e:ten G3:e:st');dynamics('cb',87,'f')
put('cb',88,'r:e Bb3:e:st r:e C4:e:st F4:e:ten G4:e:st r:q')
for p,o in [('v1',6),('v2',5)]:put(p,90,f'r:h r:e F{o}:s:ss G{o}:s Ab{o}:s A{o}:s Bb{o}:s B{o}:s:se')
put('va',89,'r:h r:q A3:e:st C4:e:ten:ts')
put('va',90,'C4:e:te Ab3:e:st C4:e:st r:e F4:e:st F4:s:ss G4:s Ab4:s A4:s Bb4:s B4:s:se')
put('vc',89,'r:h r:q A2:e:st Ab2:e:ten:ts')
put('vc',90,'Ab2:e:te Eb3:e:st Ab3:e:st r:e Bb3:e:st F3:s:ss G3:s Ab3:s A3:s Bb3:s B3:s:se')
# ---- 结束：03_extend_90.py ----

# ---- 原录入段：03_extend_96.py ----
# PDF69, second system, m91–96.
SYSTEMS.add(91);REHEARSALS[91]='I'
for p,n in [('tr1','D6'),('tr23','D5')]:
 es=seq(f'{n}:q:acc r:q r:h');es[0]['articulations'].append('falloff');put(p,91,es)
for p,a,b,c,d in [('tr1','A5','F5','B4','D5'),('tr23','F5','D5','F4','B4')]:
 put(p,92,f'r:h r:e {a}:e:st r:e {b}:e:ts')
 es=seq(f'{b}:q:te:ss {c}:e:se r:e {d}:e:st r:e r:q');es[0]['turn']=True;put(p,93,es)
put('tb',91,'G3+Eb4:e:st r:e r:e G3+Eb4:e:st r:q r:e G3+Eb4:e:st')
put('tb',92,'r:q D4:e:st r:e D4:e:ten Eb4:e:st r:q')
putv('tb',92,2,'r:q F3:e:ss Eb3:e:se F3:e:ten G3:e:st r:q')
put('tb',93,'r:h C4+A4:e:ss D4+Bb4:e Eb4+B4:e F4+C5:e:st:se')
put('tb',94,'r:e Gb4+Bb4:e:ss F4+A4:e:st:se Eb4+G4:e:ss C4+F4:e Bb3+F#4:e:st:se C4+G4:q:ten')
put('tr1',95,'r:q A4:e:ten D5:e:st F5:q:ten D5:e:st A4:e:st')
[e for e in data['tr1'][95][1] if e.get('pitch')=='F5'][0]['articulations'].append('scoop')
es=seq('G5:e:ss Ab5:e G5:e F5:e:se D5:q:ss C5:e:se r:e');es[4]['turn']=True;put('tr1',96,es)
put('tb',95,'C4+Eb4:e:st r:e r:q r:e C3:e:ten C3:e:st G2:e:st');words('tb',95,'2.',10)
put('tb',96,'Bb2+C4:e:st r:e r:e Bb2+C4:e:st r:q r:e C4:e:st');words('tb',96,'a2',14)
put('ti',91,'C3:q:acc r:q r:h');dynamics('ti',91,'f');wedge('ti',91,'stop')
for p in ('bd','cy'):put(p,91,data[p][10][1])
for p in ('pf','gt'):
 for m in range(91,97):put(p,m,'slash:q slash:q slash:q slash:q')
 for m,c in [(91,'Cm7'),(92,'Cm7/Bb'),(93,'F/A'),(94,'Ab'),(95,'Cm7'),(96,'Cm7/Bb')]:direction(p,m,'harmony',c)
 direction(p,94,'harmony','Bb',8)
for m in range(91,97):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s3_vocal(91,'C4:q C5:q Bb4:q G4:e Eb4:e',['ス','ト','レー','ト','に'])
s3_vocal(92,'F4:e F4:e F4:e Eb4:e F4:e G4:e r:e C4:e:ts',['か','つ','の','も','い','い','ド'])
s3_vocal(93,'C4:e:te C4:e Eb4:e C4:e Eb4:e F4:e Eb4:e F4:e',['ー','ラ','マ','じ','た','て','の','ぎゃ'])
s3_vocal(94,'Gb4:e Gb4:e F4:e Eb4:e F4:e G4:e r:q',['く','て','ん','も','い','い'])
s3_vocal(95,'C4:q C5:q Bb4:q G4:e Eb4:e',['いっ','ぽん','と','っ','てに'])
s3_vocal(96,'F4:e F4:e F4:e Eb4:e F4:e G4:e r:e Bb4:e:ts',['ほん','め','い','く','よ','ちょ','ー'])
for p,o in [('v1',7),('v2',6),('va',5)]:
 put(p,91,f'C{o}:w:tr:ts')
 put(p,92,f'C{o}:h:tr:te Bb{o-1}:e:ten G{o-1}:e:st r:e Eb{o-1}:e:acc:ts');dynamics(p,92,'fp',14)
 put(p,93,f'Eb{o-1}:h:te:ts Eb{o-1}:e:te D{o-1}:e:ss Eb{o-1}:e F{o-1}:e:st:se');wedge(p,93,'crescendo');wedge(p,93,'stop',10);dynamics(p,93,'f',10)
 o-=1
 put(p,94,f'r:e Gb{o}:e:ss F{o}:e:st:se Eb{o}:e:ss C{o}:e:st:se r:e G{o-1}:s:ss A{o-1}:s Bb{o-1}:s B{o-1}:s')
 put(p,95,sept(f'C{o}:s D{o}:s Eb{o}:s F{o}:s G{o}:s A{o}:s Bb{o}:s')+seq(f'C{o+1}:e:se r:e Bb{o}:q:ten G{o}:e:st Eb{o}:e:st'))
for p,o in [('v1',6),('v2',5)]:put(p,96,f'D{o}:e:ss Eb{o}:e D{o}:e C{o}:e Bb{o-1}:e G{o-1}:e Eb{o-1}:e:se F{o-1}:e:ts')
put('va',96,'F4:e:ss Gb4:e F4:e Eb4:e F4:e G4:e Eb4:e:se F4:e:ts')
put('vc',91,'C4:w:tr:ts')
put('vc',92,'C4:h:tr:te D4:e:ten Eb4:e:st r:e C4:e:acc:ts');dynamics('vc',92,'fp',14)
put('vc',93,'C4:h:te:ts C4:e:te Bb3:e:ss B3:e C4:e:st:se');wedge('vc',93,'crescendo');wedge('vc',93,'stop',10);dynamics('vc',93,'f',10)
put('vc',94,'r:e Bb3:e:ss A3:e:st:se G3:e:ss F3:e:st:se r:e G2:s:ss Ab2:s Bb2:s B2:s')
put('vc',95,sept('C3:s D3:s Eb3:s F3:s G3:s Ab3:s Bb3:s')+seq('C4:e:se r:e Bb3:q:ten G3:e:st Eb3:e:st'))
put('vc',96,'F3:e:ss Gb3:e F3:e Eb3:e F3:e G3:e Eb3:e:se F3:e:ts')
# ---- 结束：03_extend_96.py ----

# ---- 原录入段：03_extend_139.py ----
# PDF70: m97–100 ensemble, m101–117 explicitly printed multi-rests,
# m118–135 voice alone, m136–139 piano/guitar/voice.
SYSTEMS.update((97,118,126,133));REHEARSALS.update({118:'J',136:'K'})
TIME_CHANGES.update({104:(6,4),105:(4,4)});TEMPOS[104]=150
put('tr23',97,'r:h r:q r:e C5:e:st');words('tr23',97,'3.',14)
put('tb',97,'r:e G3:q.:ten F3:e:ss Eb3:e:st:se r:e Bb3+Eb4:e:st')
put('tr1',98,'r:h r:q r:e C6:e:acc:ts')
put('tr23',98,'r:e A4:q.:ten G4:e:ss F4:e:st:se r:e C5+C6:e:acc:ts')
put('tb',98,'r:e C4+Eb4:q.:ten C4+F4:e:ss C4+Eb4:e:st:se r:e Bb3+Bb4:e:acc:ts')
put('tr1',99,'C6:e:te A5:e:st C6:e:ten A5:e:st G5:e:ten F5:e:st D5:e:ten C5:e:st')
put('tr23',99,'C5+C6:e:te A4+A5:e:st C5+C6:e:ten A4+A5:e:st G4+G5:e:ten F4+F5:e:st D4+D5:e:ten C4+C5:e:st')
put('tb',99,'Bb3+Bb4:e:te G3+G4:e:st Bb3+Bb4:e:ten G3+G4:e:st F3+F4:e:ten Eb3+Eb4:e:st C3+C4:e:ten Bb2+Bb3:e:st')
for p,n in [('tr1','D5'),('tr23','D4+D5'),('tb','C3+C4'),('bt','C2'),('tu','C2')]:put(p,100,f'{n}:e:acc r:e r:q r:h')
for p in ('bt','tu'):put(p,99,'r:h F2:e:ten Eb2:e:st C2:e:ten Bb1:e:st');dynamics(p,99,'f',8)
put('ti',99,'r:h r:q G2:e G2:e');dynamics('ti',99,'f',12)
put('ti',100,'C3:q r:q r:h')
for p in ('pf','gt'):
 put(p,97,'slash:q slash:q slash:q slash:q');direction(p,97,'harmony','F/A')
 put(p,98,'slash:q slash:q slash:q slash:e Bb4:e:acc:ts');direction(p,98,'harmony','Ab');direction(p,98,'harmony','Bb',8)
 put(p,99,'Bb4:e:te G4:e Bb4:e G4:e F4:e Eb4:e C4:e Bb3:e');direction(p,99,'harmony','Ab');direction(p,99,'harmony','Bb',8)
 put(p,100,'C4:e r:e r:q r:h');direction(p,100,'harmony','C5')
for m in range(97,101):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s3_vocal(97,'Bb4:e:te G4:e Bb4:e G4:e F4:e Eb4:e r:e Bb4:e:ts',['ーっ','と','で','も','た','かく','ちょ'])
s3_vocal(98,'Bb4:e:te G4:e Bb4:e G4:e F4:e G4:e r:e Bb4:e:acc:ts',['ーっ','と','で','も','つ','よく','そう'])
s3_vocal(99,'Bb4:e:te G4:e Bb4:e G4:e F4:e Eb4:e C4:e Bb3:e',['ー','そ','れ','が','ラ','イ','バ','ル'])
s3_vocal(100,'C4:e r:e r:q r:h',['ね'])
for p,o in [('v1',5),('v2',4)]:
 put(p,97,f'F{o}:h:te F{o}:s:ss F#{o}:s G{o}:s G#{o}:s A{o}:e:st:se Bb{o}:e:ts')
 put(p,98,f'Bb{o}:h:te Bb{o}:s:ss B{o}:s C{o+1}:s C#{o+1}:s D{o+1}:e:st:se Eb{o+1}:e:acc:ts')
 put(p,99,f'Eb{o+1}:q:te D{o+1}:e:ten Eb{o+1}:e:st F{o+1}:e:ten Eb{o+1}:e:st C{o+1}:e:ten Bb{o}:e:st')
 put(p,100,f'C{o+1}:e:acc r:e r:q r:h')
put('va',97,'F4:h:te C#4:s:ss D4:s Eb4:s E4:s F4:e:st:se F4:e:ts')
put('va',98,'F4:h:te F4:s:ss F#4:s G4:s G#4:s A4:e:st:se Bb4:e:acc:ts')
put('va',99,'Bb4:q:te D4:e:ten Eb4:e:st F4:e:ten Eb4:e:st C4:e:ten Bb3:e:st')
put('va',100,'C4:e:acc r:e r:q r:h')
put('vc',97,'F3:h:te F3:s:ss F#3:s G3:s G#3:s A3:e:st:se G3:e:ts')
put('vc',98,'G3:h:te Bb3:s:ss B3:s C4:s C#4:s D4:e:st:se Eb4:e:acc:ts')
put('vc',99,'Eb4:q:te D3:e:ten Eb3:e:st F3:e:ten Eb3:e:st C3:e:ten Bb2:e:st')
put('cb',99,'r:h F3:e:ten Eb3:e:st C3:e:ten Bb2:e:st');dynamics('cb',99,'f',8)
for p in ('vc','cb'):put(p,100,'C3:e:acc r:e r:q r:h')
# The printed multirests comprise 101–103 and 105–117. Bar104 is 6/4.
s3_vocal(118,'C4:q Eb4:e Eb4:e F4:e F4:e F#4:e F#4:e',['さ','っ','き','お','と','し','た'])
s3_vocal(119,'G4:q F#4:e G4:e F4:e Eb4:e C4:e Bb3:e',['メ','ダ','ル','は','な','に','い'])
s3_vocal(120,'C4:q r:q r:h',['ろ'])
s3_vocal(122,'F4:q Ab4:e Ab4:e Bb4:e Bb4:e B4:e B4:e',['しょう','じ','き','も','の','が','わ'])
s3_vocal(123,'C5:q B4:e C5:e:ts C5:e:te Ab4:e Bb4:e Ab4:e',['た','し','は','ー','す','き','よ'])
s3_vocal(124,'G4:q G4:q Ab4:e Ab4:q G4:e:ts',['き','ん','ぎ','ん','どう'])
s3_vocal(125,'G4:h:te r:h',['ー'])
s3_vocal(126,'C4:q Eb4:e Eb4:e F4:e F4:e F#4:e F#4:e',['しょ','う','ぶ','を','す','る','き'])
s3_vocal(127,'G4:q F#4:e G4:e F4:e Eb4:e C4:e Bb3:e',['は','あ','る','の','お','じょ','う'])
s3_vocal(128,'C4:q r:q r:h',['さん？'])
s3_vocal(130,'F4:q Ab4:e Ab4:e Bb4:e Bb4:e B4:e B4:e',['わ','た','し','ほ','ん','と','は'])
s3_vocal(131,'C5:q B4:e C5:e:ts C5:e:te Ab4:e Bb4:e Ab4:e',['だい','き','らい','ー','だ','っ','た'])
for m in range(132,136):s3_vocal(m,'G4:e G4:e G4:e G4:e G4:e G4:e G4:e G4:e',['あ','な','た','が','あ','な','た','が'])
s3_vocal(136,'C4:q C5:q Bb4:q G4:e Eb4:e',['そん','な','ふ','う','で'])
s3_vocal(137,'F4:e Gb4:e F4:e Eb4:e F4:e G4:e r:q',['だい','じょ','う','ぶ','か','なあ'])
for m,rh,lh,c in [(136,'F3+A3+C4+E4','G1+G2','Fmaj7/G'),(137,'Gb3+Bb3+Db4+F4','Ab1+Ab2','Gbmaj7/Ab'),(138,'G3+B3+D4+F#4','A1+A2','Gmaj7/A'),(139,'Ab3+C4+Eb4+G4','Bb1+Bb2','Abmaj7/Bb')]:
 put('pf',m,rh+':w');put('pf',m,lh+':w',2);direction('pf',m,'harmony',c)
 put('gt',m,'r:q G5+C6:q r:q G5+C6:q');direction('gt',m,'harmony',c)
# ---- 结束：03_extend_139.py ----

# ---- 原录入段：03_extend_164.py ----
# PDF71, m140–164: visually verified repeated accompaniment and vocal motif.
SYSTEMS.update((140,146,152,159));REHEARSALS[152]='L';TEMPOS.update({156:155,160:160,164:165})
for m in range(140,165):
 src=136+(m-136)%4
 for p in ('pf','gt'):
  for st in range(1,3 if p=='pf' else 2):put(p,m,data[p][src][st],st)
words('gt',152,'simile (//)')
for m,ls in [(140,['ほん','と？','ほん','と','に']),(144,['そん','なん','じゃ','ま','か']),(148,['ね','え','ちゃん','と','き']),(152,['そん','な','ふ','う','で']),(156,['ほん','と？','ほん','と','に']),(160,['たい','やく','は','ま','か']),(164,['ね','え','ちゃん','と','こ'])]:s3_vocal(m,'C4:q C5:q Bb4:q G4:e Eb4:e',ls)
for m,ls in [(141,['だ','い','じょう','ぶ','か','なあ']),(145,['せ','ら','れ','な','い','な']),(149,['い','て','る','の','か','な']),(153,['だ','い','じょう','ぶ','か','なあ']),(157,['だ','い','じょう','ぶ','か','なあ']),(161,['せ','ら','れ','な','い','な'])]:s3_vocal(m,'F4:e Gb4:e F4:e Eb4:e F4:e G4:e r:q',ls)
for m,n in [(156,'E6'),(157,'Eb6'),(158,'D6'),(159,'Eb6'),(160,'E6'),(161,'Eb6'),(162,'D6'),(163,'Eb6'),(164,'E6')]:
 flags=':ss' if m in (156,160,164) else ':se' if m in (159,163) else ''
 put('v1',m,n+':w'+flags)
dynamics('v1',156,'mp');wedge('v1',160,'crescendo');wedge('v1',164,'stop');dynamics('v1',164,'mf')
put('v2',159,'r:q F5:h:ss B5:q:ts');dynamics('v2',159,'mp',4);wedge('v2',159,'crescendo',4)
put('v2',160,'B5:w:te:ts');put('v2',161,'B5:h.:te D6:q:ts');put('v2',162,'D6:w:te:ts')
put('v2',163,'D6:q:te:se F5:h:ss B5:q:ts');put('v2',164,'B5:w:te:ts');wedge('v2',164,'stop');dynamics('v2',164,'mf')
for m,n in [(160,'F4'),(161,'Gb4'),(162,'Ab4'),(163,'C4'),(164,'F4')]:put('va',m,n+':w'+(':ss' if m in (160,164) else ':se' if m==163 else ''))
dynamics('va',160,'mp');wedge('va',160,'crescendo');wedge('va',164,'stop');dynamics('va',164,'mf')
put('vc',164,'r:h F3:h:ss');dynamics('vc',164,'mf',8)
# ---- 结束：03_extend_164.py ----

# ---- 原录入段：03_extend_190.py ----
# PDF72 m165–190, including explicitly notated ensemble ad lib and multirests.
SYSTEMS.update((165,172));TEMPOS.update({168:170,170:175,172:180,174:185,180:107})
for m in range(165,172):
 src=136+(m-136)%4
 for p in ('pf','gt'):
  for st in range(1,3 if p=='pf' else 2):put(p,m,data[p][src][st],st)
s3_vocal(165,'F4:e Gb4:e F4:e Eb4:e F4:e G4:e r:q',['た','え','な','さ','い','よ！'])
for m,n,flags in [(165,'Eb6',''),(166,'D6',''),(167,'Ab6',':se'),(168,'G6',':ss'),(169,'F#6',':ts'),(170,'F#6',':te'),(171,'Eb6',':se'),(172,'G#6',':ss'),(173,'G6',''),(174,'F#6',''),(175,'G6',':se')]:put('v1',m,n+':w'+flags)
put('v2',165,'B5:h.:te C6:q:ts');put('v2',166,'C6:w:te:ts')
put('v2',167,'C6:q:te:se F5:h:ss B5:q:ts');put('v2',168,'B5:w:te:ts');put('v2',169,'B5:h.:te C6:q:ts');put('v2',170,'C6:w:te:ts')
put('v2',171,'C6:q:te:se F5:h:ss C#6:q:ts');put('v2',172,'C#6:w:te:ts');put('v2',173,'C#6:q:te D6:h.:ts')
put('v2',174,'D6:q:te:se F5:h:ss B5:q:ts');put('v2',175,'B5:h:te C6:h:se')
for m,n in [(165,'Gb4'),(166,'Ab4'),(167,'B4')]:put('va',m,n+':w'+(':se' if m==167 else ''))
for start in (168,172):
 put('va',start,'C4:h:ss C5:h');put('va',start+1,'Bb4:h G4:q Bb3:q');put('va',start+2,'F4:q Gb4:q F4:q Eb4:q');put('va',start+3,'F4:q B4:h.:se')
put('vc',165,'Bb3:w:se');put('vc',166,'r:h G3:h:ss');put('vc',167,'C4:w:se');put('vc',168,'r:h Bb3:h:ss');put('vc',169,'A3:h F3:h:se')
put('vc',170,'G3:h:ss Fb3:h');put('vc',171,'Bb2:h Db3:h:se');put('vc',172,'C3:h:ss Bb2:h');put('vc',173,'Ab2:h E2:h:se')
put('vc',174,'F2:q:ss Gb2:q F2:q Eb2:q');put('vc',175,'F2:q B2:q F3:q B3:q:se')
for p in ('v1','v2','va','vc'):words(p,165,'cresc.');dynamics(p,172,'f');wedge(p,172,'crescendo');wedge(p,176,'stop')
for m in range(168,176):put('cb',m,'Bb2:w'+(':te' if m>168 else '')+(':ts' if m<175 else ''))
dynamics('cb',168,'mf');words('cb',169,'cresc.');dynamics('cb',172,'f');wedge('cb',172,'crescendo');wedge('cb',176,'stop')
put('cb',176,'E2:w:acc:ts');put('cb',177,'E2:w:te:ts');put('cb',178,'E2:w:te');dynamics('cb',176,'ff')
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu'):
 for m in range(172,176):
  es=seq('slash:q slash:q slash:q slash:q')
  if p in ('tb','bt','tu'):
   for e in es:e['display']='D3'
  put(p,m,es)
 words(p,172,'ad-lib (making chaos)')
for m,rh,lh,c in [(172,'C#4+E4+A4+C#5','B1+B2','Amaj7/B'),(173,'D4+F4+Bb4+D5','C2+C3','Bbmaj7/C'),(174,'Eb4+Gb4+Cb5+Eb5','Db2+Db3','Cbmaj7/Db'),(175,'E4+G4+C5+E5','D2+D3','Cmaj7/D')]:
 put('pf',m,rh+':w');put('pf',m,lh+':w',2);direction('pf',m,'harmony',c)
 put('gt',m,'slash:q slash:q slash:q slash:q');direction('gt',m,'harmony',c)
words('gt',172,'ad-lib (making chaos)')
# m176–179 individually shown; m180–190 is the printed 11-measure rest.
# ---- 结束：03_extend_190.py ----

# ---- 原录入段：03_extend_204.py ----
# PDF73 m191–204.
SYSTEMS.update((191,198));REHEARSALS.update({191:'M',199:'N'})
for p in ('pf','gt'):
 for m in range(191,205):put(p,m,'slash:q slash:q slash:q slash:q')
 for m,c in [(191,'Eb'),(193,'E'),(195,'Eb'),(197,'Bb5'),(198,'Bb5'),(199,'Cb'),(201,'Eb'),(202,'Eb7'),(203,'Cb')]:direction(p,m,'harmony',c)
for m in range(191,205):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s3_vocal(191,'r:q r:e Ab4:e Ab4:e. G4:s:ts G4:e:te F4:e',['さ','あ','お','ー','め'])
s3_vocal(192,'Eb4:q r:q Bb4:q F4:q',['に','か','け'])
s3_vocal(193,'Ab4:q. Gb4:e Gb4:h:ts',['ま','しょ','う'])
s3_vocal(194,'Gb4:h:te r:h',['ー'])
s3_vocal(195,'r:q Eb4:q F4:e G4:e:ts G4:q:te',['そう','で','す','ー'])
s3_vocal(196,'r:q Eb4:e Eb4:e F4:e G4:e:ts G4:q:te',['み','な','さ','ま','ー'])
s3_vocal(197,'Ab4:q. G4:e G4:h',['お','ま','ち'])
s3_vocal(198,'F4:q. Eb4:e D4:q F4:q',['か','ね','の','エン'])
s3_vocal(199,'Gb4:h:ts Gb4:e:te Cb5:q Cb5:e',['タ','ー','テ','イ'])
s3_vocal(200,'Cb5:e r:e Bb4:q Ab4:e Bb4:e:ts Bb4:q:te',['メント','い','の','ち','ー'])
s3_vocal(201,'G4:q. Ab4:e Bb4:h:ts',['が','け','の'])
s3_vocal(202,'Bb4:q:te r:q r:h',['ー'])
s3_vocal(203,'r:h r:e Gb4:q Gb4:e',['こ','の'])
s3_vocal(204,'Cb5:q Bb4:q Ab4:e Bb4:q.',['じ','ん','せ','い'])
for p in ('fl','ob'):
 for m in (199,203):put(p,m,seq('r:q Cb5:q:ss')+tri('Db5:q Eb5:q F5:q'))
 for m in (200,204):put(p,m,'Gb5:h Cb6:h:se')
 put(p,201,'Bb5:w:ss');put(p,202,'Bb4:w:se');dynamics(p,199,'mf',4);words(p,199,'a2',4)
for m in (199,203):put('cl',m,seq('r:q Db4+Db5:q:ss')+tri('Eb4+Eb5:q F4+F5:q G4+G5:q'))
for m in (200,204):put('cl',m,'Ab4+Ab5:h Db5+Db6:h:se')
put('cl',201,'C5+C6:w:ss');put('cl',202,'C4+C5:w:se');dynamics('cl',199,'mf',4)
for p in ('hn12','hn34'):
 for m in (199,203):put(p,m,seq('r:q Gb4:q:ss')+tri('Ab4:q Bb4:q C5:q'))
 for m in (200,204):put(p,m,'Db5:h Gb5:h:se')
 put(p,201,'F5:w:ss');put(p,202,'F4:w:se');dynamics(p,199,'mf',4);words(p,199,'a2',4)
for p in ('cy','sn'):put(p,199,'u:w:ls');dynamics(p,199,'mf')
words('cy',199,'Crash Cymbals');words('sn',199,'Wind Chimes')
for p,o in [('v1',4),('v2',4),('va',3)]:
 put(p,198,f'r:h Bb{o}:s:ss B{o}:s C{o+1}:s C#{o+1}:s D{o+1}:s Eb{o+1}:s E{o+1}:s F{o+1}:s:se');dynamics(p,198,'mf',8)
 put(p,199,f'Gb{o+1}:w:ts');put(p,200,f'Gb{o+1}:w:te')
 put(p,201,f'G{o+1}:h.:ts G{o+1}:e:te '+(f'F{o+1}:e' if p!='va' else 'Eb3:e'))
put('v1',202,'Eb5:q.:ss F5:e:se G4:q.:ss Eb5:e:se')
put('v2',202,'Db4:q.:ss Eb4:e:se Bb3:q.:ss Db4:e:se')
put('va',202,'Db3:q.:ss Eb3:e:se G3:q.:ss Db3:e:se')
for p,n in [('v1','Db5'),('v2','Eb4'),('va','Bb3')]:put(p,203,n+':w:ts');put(p,204,n+':w:te')
# ---- 结束：03_extend_204.py ----

# ---- 原录入段：03_extend_211.py ----
# PDF74 m205–211.
SYSTEMS.add(205);REHEARSALS[207]='O'
for p in ('fl','ob'):
 put(p,205,'F5+Ab5:h Db5+F5:h');put(p,206,'F5+Ab5:h Ab5+Db6:h')
 put(p,210,'r:e Cb5:e:ss Db5:e Eb5:e F5:e G5:e Ab5:e Bb5:e');words(p,210,'a2',2);wedge(p,210,'crescendo',2)
put('cl',205,'Bb4+G5:h G4+Eb5:h');put('cl',206,'Bb4+G5:h Eb5+Bb5:h')
put('cl',210,'r:e Db4:e:ss Eb4:e F4:e G4:e Ab4:e Bb4:e C5:e');words('cl',210,'a2',2);wedge('cl',210,'crescendo',2)
for p in ('hn12','hn34'):
 put(p,205,'C5+Eb5:h Ab4+C5:h');put(p,206,'C5+Eb5:h Eb5+Ab5:h')
 n='Bb4+D5' if p=='hn12' else 'Gb4+D5';put(p,210,n+':w:acc:stop');dynamics(p,210,'f');words(p,210,'gestopft')
for p,ns in [('tb',['G3+Bb3','G3+Bb3','F3+A3','F3+Cb4']),('bt',['Eb3','Eb3','Db3','Db3'])]:
 for m,n in zip(range(207,211),ns):put(p,m,f'r:q {n}:h.:acc')
 dynamics(p,207,'mf',4)
for p in ('cy','sn'):put(p,207,'u:w:ls');dynamics(p,207,'mf')
for p,first,n in [('fl','Cb6','Eb6'),('ob','Cb6','G5+Cb6'),('cl','Db5','Db5+Ab5'),('v1','Cb6','Eb6'),('v2','Cb5','G5'),('va','Cb5','Cb4'),('vc','Cb4','Db3')]:
 put(p,211,first+':e:se:st '+(' '.join([n+':e:acc:st']*6))+' r:e');dynamics(p,211,'ff',2);wedge(p,211,'stop',2)
for p,n in [('bs','Db2+Db3'),('hn12','Bb4+D5'),('hn34','Gb4+D5'),('tr1','Ab5'),('tr23','Db5+F5'),('tb','F3+Cb4'),('bt','Db3'),('tu','Db2'),('cb','Db3')]:
 put(p,211,'r:e '+(' '.join([n+':e:acc'+('' if p=='bt' else ':st')]*6))+' r:e');dynamics(p,211,'ff',2)
for p in ('hn12','hn34'):words(p,211,'open',2)
put('bd',211,'r:e u:e u:e u:e u:e u:e u:e r:e');dynamics('bd',211,'f',2)
for p in ('pf','gt'):
 for m in range(205,212):put(p,m,'slash:q slash:q slash:q slash:q')
 for m,c in [(205,'Db'),(207,'Eb7'),(209,'Db7#11')]:direction(p,m,'harmony',c)
for m in range(205,212):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s3_vocal(205,'Bb4:w',['に'])
s3_vocal(206,'r:h r:e Ab4:e Ab4:e Ab4:e',['み','れ','ん'])
s3_vocal(207,'G4:q Eb4:e Eb4:e Db4:e Eb4:q Eb4:e:ts',['は','な','い','で','す','か'])
s3_vocal(208,'Eb4:h:te r:e Eb4:e F4:q',['ー','しょ','う'])
s3_vocal(209,'G4:q F4:e F4:e Db4:e Eb4:q Eb4:e',['が','な','い','で','す','がー'])
s3_vocal(210,'r:e Ab4:e Ab4:e G4:e Ab4:e G4:e Ab4:e G4:e',['こ','こ','が','み','ど','こ','ろ'])
s3_vocal(211,'B4:e A4:e B4:e A4:e B4:e A4:e B4:e A4:e',['さ','い','ご','の','こ','く','は','く'])
put('v1',205,'Bb4:q.:ss F4:e:se Db5:q.:ss Ab4:e:se');put('v1',206,'F5:q.:ss Db5:e:se Ab5:h')
put('v2',205,'Db4:h F4:h');put('v2',206,'Ab4:e:ten Ab4:q:ten Ab4:e:ten Db5:e:ten Db5:q:ten Db5:e:ten')
put('va',205,'Bb3:q.:ss F3:e:se Db4:q.:ss Ab3:e:se');put('va',206,'F4:q.:ss Db4:e:se Ab4:h')
for p,n in [('v1','G5'),('v2','Eb5'),('va','G4')]:put(p,207,n+':w');dynamics(p,207,'f');wedge(p,205,'crescendo');wedge(p,207,'stop')
put('v1',208,'G5:e:st r:e F5:e:st r:e Eb5:e:st G4:q.:ten');put('v1',209,'B4:w')
put('v2',208,'Eb5:e:st r:e Db5:e:st r:e Eb5:e:st Eb4:q.:ten');put('v2',209,'G4:q:ss F4:q Db4:e Eb4:q.:se')
put('va',208,'G4:e:st r:e F4:e:st r:e Eb4:e:st G3:q.:ten');put('va',209,'B3:w')
for p,s in [('v1','r:e Cb5:e:ss Db5:e Eb5:e F5:e G5:e Ab5:e Bb5:e'),('v2','r:e Eb4:e:ss F4:e G4:e Ab4:e G4:e Ab4:e Bb4:e'),('va','r:e Cb4:e:ss Db4:e Eb4:e F4:e G4:e Ab4:e Bb4:e'),('vc','r:e Cb3:e:ss Db3:e Eb3:e F3:e G3:e Ab3:e Bb3:e')]:put(p,210,s);wedge(p,210,'crescendo',2)
# ---- 结束：03_extend_211.py ----

# ---- 原录入段：03_extend_218.py ----
# PDF75 m212–218. Chromatic passage is entered in each part's written pitch.
SYSTEMS.add(212);REHEARSALS[212]='P'
for p in ('pf','gt'):
 for m in range(212,219):put(p,m,'slash:q slash:q slash:q slash:q')
 for m,c in [(212,'Eb'),(214,'E7'),(216,'Eb')]:direction(p,m,'harmony',c)
for m in range(212,219):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
s3_vocal(212,'B4:w',['タイム']);s3_vocal(214,'r:h r:q Ab4:e Ab4:e',['う','つ'])
s3_vocal(215,'B4:e A4:e B4:e A4:e B4:e A4:e B4:e A4:e',['し','だ','さ','れ','る','よ','ハ','イ']);s3_vocal(216,'B4:w',['ライト'])
def s3_chromatic(p,m,ns,firstrest=False,accent=False):
 tokens=(['r:q'] if firstrest else [])+[n+':q:ten'+(':acc' if accent else '') for n in ns]
 put(p,m,tri(' '.join(tokens[:3]))+tri(' '.join(tokens[3:])))
for p,ns in [('fl',['G5','Ab5','A5','Bb5','B5']),('ob',['G4','Ab4','A4','Bb4','B4']),('cl',['A3+A4','Bb3+Bb4','B3+B4','C4+C5','C#4+C#5']),('bs',['Eb2+Eb3','E2+E3','F2+F3','F#2+F#3','G2+G3']),('tb',['Eb3','E3','F3','F#3','G3']),('bt',['Eb2','E2','F2','F#2','G2']),('tu',['Eb2','E2','F2','F#2','G2']),('v1',['G5','Ab5','A5','Bb5','B5']),('v2',['G4','Ab4','A4','Bb4','B4']),('va',['Eb3','E3','F3','F#3','G3']),('vc',['Eb2','E2','F2','F#2','G2']),('cb',['Eb3','E3','F3','F#3','G3'])]:s3_chromatic(p,216,ns,True);dynamics(p,216,'f',Fraction(8,3))
for p in ('fl','ob','tb'):words(p,216,'a2')
for p,ns in [('fl',['C6','C#6','D6','Eb6','E6','F6']),('ob',['C5','C#5','D5','Eb5','E5','F5']),('cl',['D4+D5','A4+A5','Ab4+Ab5','G4+G5','F#4+F#5','F4+F5']),('bs',['Ab2+Ab3','A2+Eb4','Bb2+D4','B2+Db4','C3+C4','C#2+B3']),('tb',['Ab3','Eb4','D4','Db4','C4','B3']),('bt',['Ab2','A2','Bb2','B2','C3','C#3']),('tu',['Ab1','A1','Bb1','B1','C2','C#2']),('v1',['C6','C#5+C#6','D5+D6','Eb5+Eb6','E5+E6','F5+F6']),('v2',['C5','G5','Gb5','F5','E5','Eb5']),('va',['Ab3','Eb4','D4','Db4','C4','B3']),('vc',['Ab2','A2','Bb2','B2','C3','C#2']),('cb',['Ab2','A2','Bb2','B2','C3','C#3'])]:s3_chromatic(p,217,ns)
for p,ns in [('fl',['F#6','G6','Ab6','A6','Bb6','B6']),('ob',['F#5','G5','Ab5','A5','Bb5','B5']),('tr23',['G#4+G#5','A4+A5','Bb4+Bb5','B4+B5','C5+C6','C#5+C#6']),('bt',['D3','Eb3','E3','F3','F#3','G3']),('tu',['D2','Eb2','E2','F2','F#2','G2']),('v1',['F#5+F#6','G5+G6','Ab5+Ab6','A5+A6','Bb5+Bb6','B5+B6']),('vc',['D2','Eb2','E2','F2','F#2','G2']),('cb',['D3','Eb3','E3','F3','F#3','G3'])]:s3_chromatic(p,218,ns,accent=p not in ('fl','ob'))
for p,ns in [('cl',['E4+E5','D#4+D#5','D4+D5','C#4+C#5','C4+C5','B3+B4','Bb3+Bb4','A3+A4']),('bs',['Bb3','A3','G#3','G3','F#3','F3','E3','Eb3']),('hn12',['A4+A5','G#4+G#5','G4+G5','F#4+F#5','F4+F5','E4+E5','Eb4+Eb5','D4+D5']),('hn34',['A4+A5','G#4+G#5','G4+G5','F#4+F#5','F4+F5','E4+E5','Eb4+Eb5','D4+D5']),('tr1',['E5','D#5','D5','C#5','C5','B4','Bb4','A4']),('tb',['Bb3','A3','G#3','G3','F#3','F3','E3','Eb3']),('v2',['D5','C#5','C5','B4','Bb4','A4','G#4','G4']),('va',['Bb3','A3','G#3','G3','F#3','F3','E3','Eb3'])]:put(p,218,' '.join(n+':e:ten:acc' for n in ns))
putv('bs',218,2,tri('D2:q:ten:acc Eb2:q:ten:acc E2:q:ten:acc')+tri('F2:q:ten:acc F#2:q:ten:acc G2:q:ten:acc'))
for p in ('hn12','hn34','tr1','tr23'):dynamics(p,218,'f')
put('bd',217,'u:w:tr:ts');put('bd',218,'u:w:tr:te');dynamics('bd',217,'mf');wedge('bd',217,'crescendo');wedge('bd',218,'stop',16);dynamics('bd',218,'f',16)
wedge('pf',217,'crescendo');wedge('pf',218,'stop',16);dynamics('pf',218,'f',16)
# ---- 结束：03_extend_218.py ----

# ---- 原录入段：03_extend_268.py ----
# PDF76 m219–268. Source multirests:219–220, then221–238.
SYSTEMS.update((219,245,253,262));TEMPOS.update({221:135,261:118});KEY_CHANGES[262]=-6
REHEARSALS.update({239:'Q',245:'R',253:'S',262:'T'})
SOUND_PROGRAM_CHANGES['pf',239]=5;SOUND_PROGRAM_CHANGES['pf',245]=1
for m in list(range(239,245))+list(range(249,269)):put('pf',m,'slash:q slash:q slash:q slash:q')
for m in range(239,269):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('pf',245,'r:h Eb4+Eb5:h');put('pf',246,'F4+F5:h G4+G5:h');put('pf',247,'D4+D5:h. C4+C5:q:ts');put('pf',248,'C4+C5:w:te')
words('pf',239,'Electric Piano (Fender Rose Sound)');words('pf',245,'Acoustic Piano');dynamics('pf',245,'mf',8)
for m,c in [(239,'Eb/Ab'),(241,'Cm9'),(243,'Eb/Ab'),(244,'Ab/Bb'),(245,'Eb/Ab'),(247,'Cm9'),(249,'Abmaj7'),(251,'Cm9'),(252,'Bbm7'),(253,'Fm9'),(254,'Ebsus2/G'),(255,'Abmaj7'),(256,'Fm7/Bb'),(257,'Fm9'),(258,'Ebsus2/G'),(259,'Abmaj9'),(260,'Bb7'),(261,'Cbmaj7'),(262,'Gbmaj7'),(263,'Bbm7/F'),(264,'Ebm7'),(265,'Dbsus4'),(266,'Cbmaj7'),(267,'Gbsus2/Bb'),(268,'Abmaj7')]:direction('pf',m,'harmony',c)
for m,c in [(252,'Eb7'),(256,'Bb7'),(261,'Db7')]:direction('pf',m,'harmony',c,8)
words('pf',262,'simile (//)')
for p in ('v1','v2'):
 for m in (245,246,247):put(p,m,'Bb5:w'+(':te' if m>245 else '')+(':ts' if m<247 else ''))
 dynamics(p,245,'p');wedge(p,247,'crescendo');wedge(p,248,'stop');dynamics(p,248,'mf')
put('v1',248,'G5:q.:ss Eb5:e:se:ts Eb5:q:te G4:q:ts');put('v1',249,'G4:w:te');put('v1',250,'C5:h G5:h');put('v1',251,'D5:w');put('v1',252,'Bb4:h.:ss C4:q:se')
put('v2',248,'D5:e:ss Eb5:e Bb4:e D5:e Bb4:e G4:e:se Eb4:q:ts');put('v2',249,'Eb4:w:te:ts');put('v2',250,'Eb4:h:te Ab4:h');put('v2',251,'G4:w');put('v2',252,'Db4:q:ss F4:q Eb4:q C4:q:se')
put('va',245,'r:h Eb4:h');dynamics('va',245,'mf',8)
put('va',246,'F4:h G4:h');put('va',247,'D4:h. Bb3:q:ts');put('va',248,'Bb3:h:te G3:h');put('va',249,'Ab3:w:ts');put('va',250,'Ab3:h:te C4:h');put('va',251,'Bb3:h:ss C4:h:se');put('va',252,'Ab3:h G3:h:ss')
put('vc',246,'r:h Ab3:h');dynamics('vc',246,'p',8);put('vc',247,'G3:w:ts');wedge('vc',247,'crescendo')
put('vc',248,'G3:h:te Eb3:h:ss');dynamics('vc',248,'mf');wedge('vc',248,'stop');put('vc',249,'Eb3:q:se r:q Ab2:h');put('vc',250,'G3:h Eb3:h');put('vc',251,'C3:w');put('vc',252,'Bb2:h Eb2:h')
for p in ('v1','v2','va','vc'):wedge(p,249,'crescendo');wedge(p,251,'stop');wedge(p,252,'diminuendo');wedge(p,253,'stop');dynamics(p,253,'mf')
put('v1',253,'G4:h.:ss C4:q:se');put('v1',254,'F4:q:ss Eb4:q D4:q. Eb4:e:se');put('v1',255,'Bb4:w');put('v1',256,'C5:h:ss D5:h:se');put('v1',257,'Eb5:h:ss G4:q Eb5:q:se');put('v1',258,'F5:q:ss Eb5:q D5:q. Eb5:e:se');put('v1',259,'Bb5:h.:ss Ab5:e G5:e:se');put('v1',260,'F5:w');put('v1',261,'Gb5:w')
put('v2',253,'Eb4:h.:ss C4:q:se');put('v2',254,'Bb3:w');put('v2',255,'Eb4:w');put('v2',256,'C4:h:ss D4:h:se');put('v2',257,'Eb4:h:ss G4:h:se');put('v2',258,'F4:q:ss Eb4:q D4:q. Eb4:e:se');put('v2',259,'Bb4:h.:ss Eb5:q:se');put('v2',260,'Bb4:h:ss D4:h:se');put('v2',261,'Gb4:h:ss Ab4:h:se')
put('va',253,'G3:q:se Ab3:h.');put('va',254,'F3:q:ss Eb3:q D3:q. Eb3:e:se');put('va',255,'G3:h:ss Ab3:q G3:q:se');put('va',256,'F3:q:ss G3:q Ab3:q Bb3:q:se');put('va',257,'Ab3:h:ss C4:h:se');put('va',258,'Bb3:h:ss F3:q. G3:e:se');put('va',259,'Eb4:q:ss Ab3:q C4:h:se');put('va',260,'D4:q:ss Bb3:q Ab3:q Bb3:q:se');put('va',261,'Eb4:w')
for m,n in [(253,'F2'),(254,'G2'),(255,'Ab2'),(256,'Bb2')]:put('vc',m,n+':w')
for m,a,b in [(257,'F2','F3'),(258,'Eb3','Bb2'),(259,'Ab2','Eb3'),(260,'F3','Bb2'),(261,'Cb3','Db3')]:put('vc',m,f'{a}:h:ss {b}:h:se')
for m,n in [(253,'F3'),(254,'G3'),(255,'Ab3'),(256,'Bb2'),(257,'F2'),(258,'G2'),(259,'Ab2'),(260,'Bb2')]:put('cb',m,n+':w')
put('cb',261,'Cb3:h:ss Db3:h:se');dynamics('cb',253,'mf')
for p in ('v1','v2','va','vc','cb'):wedge(p,255,'crescendo');wedge(p,257,'stop');wedge(p,261,'crescendo');wedge(p,262,'stop')
s3_vocal(262,'Db4:q Ab4:q Gb4:q F4:e Gb4:e',['こ','わ','い','よ','ね'])
s3_vocal(263,'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db4:e:ts',['ま','ぶ','し','す','ぎ','て','だ'])
s3_vocal(264,'Db4:e:te Db4:e Gb4:e Db4:e Gb4:e Ab4:e F4:e Ab4:e:ts',['ー','け','ど','い','ま','は','ひ','と'])
s3_vocal(265,'Ab4:e:te Bbb4:e Ab4:e Gb4:e Ab4:e Bb4:q.',['り','ぶ','た','い','じゃ','ない'])
s3_vocal(266,'Db4:q Ab4:q Gb4:q F4:e Gb4:e',['こ','こ','ろ','を','さ'])
s3_vocal(267,'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db5:e:ts',['ら','け','だ','し','た','ら','も'])
s3_vocal(268,'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:e Gb4:q Db5:e:ts',['っ','と','す','な','お','に','え'])
# ---- 结束：03_extend_268.py ----

# ---- 原录入段：03_extend_287.py ----
# PDF77, m269–287, manually read from the printed parts.
SYSTEMS.update((269,275,281));REHEARSALS.update({270:'U',278:'V'})
put('cy',269,'r:h u:h:tr:ts');words('cy',269,'Suspended Cymbal');dynamics('cy',269,'p',8);wedge('cy',269,'crescendo',8)
put('cy',270,'u:q:te:ls r:q r:h');dynamics('cy',270,'f');wedge('cy',270,'stop')
for m in range(269,278):put('pf',m,'slash:q slash:q slash:q slash:q')
for m in range(269,288):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
put('pf',278,'Db4:q Ab4:q Gb4:q F4:e Gb4:e');words('pf',278,'Melody')
put('pf',279,'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db4:e:ts')
put('pf',280,'Db4:e:te Db4:e Gb4:e Db4:e Gb4:e Ab4:q Ab4:e:ts')
put('pf',281,'Ab4:e:te Bbb4:e Ab4:e Gb4:e Ab4:e Bb4:q.')
put('pf',282,'Db4:q Ab4:q Gb4:q F4:e Gb4:e')
put('pf',283,'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db5:e:ts')
put('pf',284,'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:e Gb4:q Db5:e:ts')
put('pf',285,'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:e Bb4:e Ab4:e Gb4:e')
put('pf',286,'Db4:q Ab4:q Gb4:q F4:e Gb4:e')
put('pf',287,'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db4:e:ts')
for m,c in [(269,'Cb/Db'),(270,'Gbmaj7'),(271,'Bbm7/F'),(272,'Ebm7'),(273,'Dbsus4'),(274,'Cbmaj7'),(275,'Gbsus2/Bb'),(276,'Abmaj7'),(277,'Cb/Db'),(278,'Gbmaj7'),(279,'Bbm7/F'),(280,'Ebm7'),(281,'Dbsus4'),(282,'Cbmaj7'),(283,'Gbsus2/Bb'),(284,'Abmaj7'),(285,'Cb/Db'),(286,'Gbmaj7'),(287,'Bbm7/F')]:direction('pf',m,'harmony',c)
for m in (269,277,285):direction('pf',m,'harmony','Db',8)
s3_vocal(269,'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:e Bb4:q r:e',['ー','ん','じ','ら','れ','る'])
s3_vocal(270,'Db4:q Ab4:q Gb4:q F4:e Gb4:e',['わ','た','し','た','ち'])
s3_vocal(271,'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db4:e:ts',['ぶ','た','い','しょ','う','じょ','ぶ'])
s3_vocal(272,'Db4:e:te Db4:e Gb4:e Db4:e Gb4:e Ab4:e Gb4:e Ab4:e',['ー','た','い','う','ら','で','な','が'])
s3_vocal(273,'Ab4:e Bbb4:e Ab4:e Gb4:e Ab4:e Bb4:q.',['し','た','な','み','だ','も'])
s3_vocal(274,'Db4:q Ab4:q Gb4:q F4:e Gb4:e',['そ','の','わ','け','も'])
s3_vocal(275,'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db5:e:ts',['お','し','え','て','ほ','しい','ライ'])
s3_vocal(276,'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:e Gb4:q Db5:e:ts',['ー','バ','ル','だ','か','ら','わ'])
s3_vocal(277,'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:q Gb4:q',['ー','か','ち','あ','え','る'])
s3_vocal(278,'Gb4:w',['の'])
for p,o in [('v1',5),('v2',4)]:
 put(p,269,seq('r:h r:q')+sept(f'Db{o}:s:ss Eb{o}:s F{o}:s Gb{o}:s Ab{o}:s Bb{o}:s Cb{o+1}:s:se'));dynamics(p,269,'f',12)
for p in ('va','vc','cb'):dynamics(p,270,'f')
for m,s in {
270:'Db6:w:ts',271:'Db6:h:te:ts Db6:e:te Bb5:e Ab5:e Gb5:e:ts',272:'Gb5:w:te',273:'F5:h:ss Bb4:q F4:q:se',274:'Db5:h. Ab5:q:ts:ss',275:'Ab5:q.:te Gb5:e Db5:e Gb5:e Ab5:e Bb5:e:se',276:'Db6:w:ss',277:'Db6:h Bb5:e Ab5:s Gb5:s F5:s Eb5:s Db5:s Cb5:s:se',278:'Db5:h Db4:h:ts',279:'Db4:h:te Ab4:q:ss Gb4:q:se',280:'Db4:w:ts',281:'Db4:h:te Ab4:e:ss Bb4:e F5:e Db5:e:se',282:'Bb4:h.:ss F4:e Gb4:e:se',283:'F4:h:ss Ab4:q Gb4:q:se',284:'Db4:h:ss Eb4:h:se',285:'F4:q:ss Gb4:q Ab4:e Bb4:e Cb5:e:se Db5:e:ts:ss',286:'Db5:q:te Bb5:h Ab5:q:ts',287:'Ab5:h:te Cb6:e Bb5:e Ab5:e Gb5:e'}.items():put('v1',m,s)
for m,s in {
270:'Db5:h:ss Bb4:h:se',271:'Ab4:h:ss Db5:e Gb5:e F5:e Db5:e:se',272:'Bb4:h:ss Ab4:h:se',273:'F4:h:ss Db4:h:se',274:'Eb4:w:ss',275:'Db4:h Db4:e Gb4:e Ab4:e Bb4:e:se',276:'Db5:w:ts',277:'Db5:h:te:ts Db5:e:te Cb5:s:ss Bb4:s Ab4:s Gb4:s F4:s Eb4:s:se',278:'Db4:w:ts',279:'Db4:h:te Ab4:q:ss Gb4:q:se',280:'Db4:w',281:'Bb3:h:ss F4:h:se',282:'Db4:q:ss Eb4:e:ts Eb4:e:te Db4:q Cb4:q:se',283:'Db4:h.:ss Bb3:e Cb4:e:se',284:'Bb3:h:ss Cb4:h:se',285:'Db4:q:ss Eb4:q F4:h:se',286:'Ab4:e:ss Bb4:e Db4:q Db5:h:se',287:'Bb4:h:ss Ab4:h:se'}.items():put('v2',m,s)
for m,s in {
270:'Db4:e:ss Cb4:e Bb3:e Gb3:e:ts Gb3:h:te:se',271:'F3:h:ss Db4:e Bb3:e Ab3:q:se',272:'Gb3:h:ss Bb3:h:se',273:'Ab3:e:ss Bbb3:e Ab3:e Gb3:e F3:h:se',274:'Gb3:w:ts:ss',275:'Gb3:h:te Bb3:h:se',276:'Eb4:h.:ss:ts Eb4:e:te Gb4:e:se',277:'Cb4:w',278:'Bb3:w',279:'Ab3:w',280:'Gb3:w',281:'F3:h:ss Db4:q F3:q:se',282:'Gb3:h.:ss Eb3:q:se',283:'Ab3:e:ss Bb3:e Ab3:e Gb3:e:ts Gb3:e:te F3:e Db3:q:se',284:'Gb3:e:ss Db3:e Gb3:e Db3:e Gb3:e Db3:e Gb3:e Ab3:e:se',285:'F3:e:ss Ab3:e Gb3:e Bb3:e Ab3:e Db4:e:se Cb4:q',286:'Bb3:w',287:'Db4:h:ss F4:e Gb4:e F4:e Db4:e:se'}.items():put('va',m,s)
for m,s in {
270:'Db4:e:ss Cb4:e Bb3:e Gb3:e:ts Gb3:q:te:se Db3:q:ts:ss',271:'Db3:h:te Gb2:q Bb2:q:se',272:'Eb3:w',273:'Db3:h:ss Ab2:h:se',274:'Cb3:w',275:'Bb2:w',276:'Ab2:w',277:'Db3:w',278:'Gb2:w',279:'F2:w',280:'Eb3:w',281:'Db3:w',282:'Cb3:w',283:'Bb2:w',284:'Ab2:h.:ss Bb2:e Cb3:e:se',285:'Db3:w',286:'Db3:h:ss Gb2:h:se',287:'F3:h:ss Db3:h:se'}.items():put('vc',m,s)
for m,s in {
270:'Gb2:w',271:'F2:w',272:'Eb3:w',273:'Db3:h:ss Ab2:h:se',274:'Cb3:w',275:'Bb2:w',276:'Ab2:w',277:'Db3:w',278:'Gb2:w',279:'F2:w',280:'Eb3:w',281:'Db3:w',282:'Cb3:w',283:'Bb2:w',284:'Ab2:h.:ss Bb2:e Cb3:e:se',285:'Db3:w',286:'Gb2:w',287:'F3:w'}.items():put('cb',m,s)
for p in ('v1','v2'):wedge(p,277,'diminuendo',8);wedge(p,278,'stop')
for p in ('v1','v2','va','vc','cb'):dynamics(p,278,'mf')
# ---- 结束：03_extend_287.py ----

# ---- 原录入段：03_extend_299.py ----
# PDF78, m288–299.
SYSTEMS.update((288,294));REHEARSALS[294]='W'
for m,s in {288:'Db4:e:te Db4:e Gb4:e Db4:e Gb4:e Ab4:q Ab4:e:ts',289:'Ab4:e:te Bbb4:e Ab4:e Gb4:e Ab4:e Bb4:q.',290:'Db4:q Ab4:q Gb4:q F4:e Gb4:e',291:'Ab4:e Bb4:e Ab4:e Gb4:e Ab4:e Bb4:q Db5:e:ts',292:'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:e Gb4:q Db5:e:ts',293:'Db5:e:te Bb4:e Db5:e Bb4:e Ab4:e Bb4:e Ab4:e Gb4:e'}.items():put('pf',m,s)
for m in range(294,300):put('pf',m,'slash:q slash:q slash:q slash:q')
words('pf',294,'Backing')
for m in range(288,300):put('pf',m,[{'forward':True,'dur':Fraction(16)}],2)
for m,c in [(288,'Ebm7'),(289,'Dbsus4'),(290,'Dbbmaj7'),(291,'Gbsus2/Bb'),(292,'Abmaj7'),(293,'Cb/Db'),(294,'Gbmaj7'),(295,'Bbm7/F'),(296,'Ebm7'),(297,'Dbsus4'),(298,'Cbmaj7'),(299,'Gbsus2/Bb')]:direction('pf',m,'harmony',c)
direction('pf',293,'harmony','Db',8)
put('ti',293,'r:h Db3:h:tr:ts');dynamics('ti',293,'p',8);wedge('ti',293,'crescendo',8)
put('ti',294,'Gb2:q r:q r:h');dynamics('ti',294,'f');wedge('ti',294,'stop')
# The source changes from tenor trumpet to B-flat piccolo trumpet here.
TRANSPOSE_CHANGES['tr1',294]=(-1,-2,1)
put('tr1',297,seq('r:q Eb5:q')+tri('Ab5:q:ss G5:q Eb5:q:se'));words('tr1',297,'Piccolo Trumpet in B♭');words('tr1',297,'marc.',4);dynamics('tr1',297,'f',4)
put('tr1',298,'Db5:h.:ts Db5:e:te Eb5:s:ss F5:s:se');put('tr1',299,'Eb5:q. Eb5:e Ab5:h:ss')
put('tr23',294,'Eb4:q Bb4:q Ab4:h:ts');words('tr23',294,'2.');dynamics('tr23',294,'mf')
put('tr23',295,seq('Ab4:q:te Gb4:q')+tri('Ab4:q:ss Bb4:q C5:q:se'))
put('tr23',296,'Eb4:q. Eb4:e Ab4:h:ts');put('tr23',297,'Ab4:q.:te r:e r:h');wedge('tr23',297,'diminuendo');wedge('tr23',297,'stop',6)
put('tr23',298,'r:h Ab4:q. Bb4:s:ss C5:s:se');put('tr23',299,'Ab4:q. Ab4:e C5:h:ss')
for p,n in [('tb','Gb3+Bb3'),('bt','Db3')]:
 for m in (294,295,296,297):put(p,m,n+':w'+(':ts' if m%2==0 else ':te'))
 dynamics(p,294,'mf')
put('tb',298,'Eb3+Gb3:w');put('tb',299,'Gb3+Db4:w');put('bt',298,'Cb3:w');put('bt',299,'Db3:w')
for m,n in [(294,'Gb2'),(295,'F2'),(296,'Eb2'),(297,'Db2'),(298,'Cb2'),(299,'Bb1')]:put('tu',m,n+':w')
dynamics('tu',294,'mf')
PERCUSSION_MIDI_CHANGES['sn',294]=39;words('sn',294,'Snare Drum')
for m in (294,296,298):
 es=seq('u:e u:e u:e u:s u:s u:s u:s u:s u:s u:e u:e');es[-1]['trem']=2;put('sn',m,es)
for m in (295,297,299):put('sn',m,'u:s u:s u:s:acc u:s u:s u:s:acc u:s u:s u:e u:e u:q:tr')
for m,s in {288:'Db5:h:se Bb5:h:ts',289:'Bb5:h:te Ab5:q:ss Db6:q:se',290:'Gb5:h Eb6:h:ts',291:'Eb6:h:te Db6:h',292:'Gb6:w:ts',294:'Db5:w',295:'Bb4:w:ss',296:'Bb4:h:se Db5:h:ts',297:'Db5:h:te Bb5:h',298:'Gb5:w:ts',299:'Gb5:h:te Bb4:h'}.items():put('v1',m,s)
put('v1',293,seq('Gb6:h:te F6:s Eb6:s Db6:s Cb6:s')+quint('Bb5:s Ab5:s Gb5:s F5:s Eb5:s'))
for m,s in {288:'Gb4:h:ss Gb5:h:se',289:'Db5:h Ab4:q:ss F4:q:se',290:'Ab4:e:ss Bb4:q.:se Db5:h:ts',291:'Db5:h:te F5:h',292:'Ab5:w:ts',294:'Bb4:h:ss Gb4:h:se',295:'Db4:h:ss Gb4:q F4:q:se',296:'Gb4:w',297:'Ab4:w',298:'Gb4:w:ts',299:'Gb4:w:te'}.items():put('v2',m,s)
put('v2',293,seq('Ab5:h:te Db6:s Cb6:s Bb5:s Ab5:s')+quint('Gb5:s F5:s Eb5:s Db5:s Cb5:s'))
for m,s in {288:'Bb3:h:ss Gb4:q:se F4:q:ts:ss',289:'F4:e:te Gb4:e F4:e Db4:e F3:q Bb3:q:se',290:'Gb3:h Eb4:h:ts',291:'Eb4:h:te Db4:h',292:'Bb4:h:acc Ab4:q:acc Gb4:q:acc',293:'Db4:h:acc:ss Cb4:h:se',294:'Gb3:q:ss Ab3:q Bb3:h:se',295:'Ab3:h Eb4:h:ts',296:'Eb4:w:te:ts',298:'Eb4:w',299:'Db4:w'}.items():put('va',m,s)
put('va',297,seq('Eb4:h:te')+tri('Gb4:q:ss F4:q Db4:q:se'))
for p in ('vc','cb'):
 for m,n in [(288,'Eb3'),(289,'Db3'),(290,'Cb3'),(291,'Bb2')]:put(p,m,n+':w')
 put(p,293,'Db3:w:acc')
put('vc',292,'Bb3:h:acc Ab3:q:acc Gb3:q:acc');put('cb',292,'Ab2:h Ab3:h')
for p,ns in [('vc',['Gb2','F2','Eb2','Db2','Cb3','Bb2']),('cb',['Gb3','F3','Eb3','Db3','Cb3','Bb2'])]:
 for m,n in zip(range(294,300),ns):put(p,m,f'{n}:q. r:e {n}:q. r:e')
for p in ('v1','v2','va','vc','cb'):wedge(p,293,'crescendo');wedge(p,294,'stop');dynamics(p,294,'f')
# ---- 结束：03_extend_299.py ----

# ---- 原录入段：03_extend_304.py ----
# PDF79 m300–304.
SYSTEMS.add(300);REHEARSALS[302]='X'
for p,ns in [('fl',['Db6','Gb6','F6','Eb6','Ab6']),('ob',['Db5','Gb5','F5','Eb5','Ab5']),('cl',['Eb5','Ab5','G5','F5','Bb5'])]:
 a,b,c,d,e=ns
 put(p,302,f'{a}:q:ss {b}:q {c}:q {d}:e {c}:e');dynamics(p,302,'f');words(p,302,'a2')
 put(p,303,f'{b}:e {e}:e {b}:e {c}:e {b}:e {e}:e:se r:e {a}:e:ss:ts')
 put(p,304,f'{a}:e:te {a}:e {b}:e {a}:e {b}:e {e}:e {b}:e {e}:e:ts')
for m,n in [(302,'Gb2'),(303,'F2'),(304,'Eb2')]:
 putv('bs',m,1,'Db3:w'+(':te' if m==303 else ':ts'));putv('bs',m,2,n+':w')
dynamics('bs',302,'mf')
put('tr1',300,seq('Ab5:q:se r:e Eb5:e')+tri('Ab5:q Bb5:q C6:q'));put('tr1',301,'Bb5:w');put('tr1',303,'r:h Eb5:q. Eb5:e:st');put('tr1',304,'C6:h:acc Bb5:h:acc')
put('tr23',300,'Bb4:w:se');put('tr23',301,'r:h Eb4:h')
put('tr23',302,tri('Eb4:q:ten Eb4:q:ten Eb4:q:ten')+seq('Ab4:h:ts'));dynamics('tr23',302,'mf')
put('tr23',303,'Ab4:h:te r:h');put('tr23',304,tri('Ab4:e Ab4:e Ab4:e')+tri('Ab4:e Ab4:e Ab4:e')+seq('Eb5:h:acc:ts'))
put('tb',300,'Ab3+Cb4:w');put('tb',301,'Gb3+Ab3:h F3+Ab3:h');put('bt',300,'Eb3:w');put('bt',301,'Db3:w');put('tu',300,'Ab1:w');put('tu',301,'Db2:w')
for p,n in [('tb','Gb3+Bb3'),('bt','Db3')]:
 for m in (302,303,304):put(p,m,n+':w'+(':te' if m==303 else ':ts'))
 dynamics(p,302,'mf')
for m,n in [(302,'Gb2'),(303,'F2'),(304,'Eb2')]:put('tu',m,n+':w')
dynamics('tu',302,'mf')
put('ti',301,'r:h Db3:h:tr');dynamics('ti',301,'p',8);wedge('ti',301,'crescendo',8)
put('ti',302,'Gb2:q r:q r:h');dynamics('ti',302,'f');wedge('ti',302,'stop')
for m,dyn in [(302,'f'),(304,'mf')]:
 put('bd',m,'u:q:ls r:q r:h');dynamics('bd',m,dyn);put('cy',m,'u:w:ls');dynamics('cy',m,dyn)
for m in (300,302,304):
 es=seq('u:e u:e u:e u:s u:s u:s u:s u:s u:s u:e u:e');es[-1]['trem']=2;put('sn',m,es)
for m in (301,303):put('sn',m,'u:s u:s u:s:acc u:s u:s u:s:acc u:s u:s u:e u:e u:q:tr')
TRANSPOSE_CHANGES['xy',302]=(0,0,0);SOUND_PROGRAM_CHANGES['xy',302]=15
for m in (302,303,304):put('xy',m,'Db5:w')
words('xy',302,'Tubular Bells');dynamics('xy',302,'f')
for m,c in [(300,'Abmaj7'),(301,'Cb/Db'),(302,'Gbmaj7'),(303,'Bbm7/F'),(304,'Ebm7')]:
 put('pf',m,'slash:q slash:q slash:q slash:q');put('pf',m,[{'forward':True,'dur':Fraction(16)}],2);direction('pf',m,'harmony',c)
direction('pf',301,'harmony','Db',8)
put('v1',300,'Cb5:h:ss Eb5:h:se');put('v2',300,'Ab4:h:ss Gb4:h:se')
for p,n in [('v1','Db5'),('v2','F4')]:
 put(p,301,f'{n}:h F4:s:ss Gb4:s Ab4:s Bb4:s Cb5:s Db5:s Eb5:s F5:s:se');wedge(p,301,'crescendo',8)
put('v1',302,'Gb5:w');put('v1',303,'Db6:h:ts Db6:e:te Bb5:e:ss Ab5:e:se Gb5:e:ts');put('v1',304,'Gb5:w:te:ts')
put('v2',302,'Gb5:h Bb4:h:ts');put('v2',303,'Bb4:h:te Ab4:h');put('v2',304,'Bb4:h Db5:h')
put('va',300,'Eb4:w');put('va',301,'Db4:h Db4:h:ts');put('va',302,'Db4:w:te');put('va',303,'Gb4:h F4:h:ts');put('va',304,'F4:h:te Eb4:h');wedge('va',301,'crescendo',8)
for p in ('vc','cb'):
 for m,n in [(300,'Ab2'),(302,'Gb3'),(303,'F3'),(304,'Eb3')]:put(p,m,f'{n}:q. r:e {n}:q. r:e')
 put(p,301,'Db3:q. r:e Db3:h');wedge(p,301,'crescendo',8)
for p in ('v1','v2','va','vc','cb'):wedge(p,302,'stop');dynamics(p,302,'f')
# The timpani roll before W has no tie: its next attack changes pitch.
for e in data['ti'][293][1]:
 if 'tie_start' in e:e.pop('tie_start')
# ---- 结束：03_extend_304.py ----

# ---- 原录入段：03_extend_309.py ----
# PDF80 m305–309.
SYSTEMS.add(305)
put('fl',305,'Ab6:e:te Bbb6:e Ab6:e Gb6:e Ab6:e Bb6:e:se r:q')
put('ob',305,'Ab5:e:te Bbb5:e Ab5:e Gb5:e Ab5:e Bb5:e:se r:q')
put('cl',305,'Bb5:e:te Cb6:e Bb5:e Ab5:e Bb5:e C6:e:se r:q')
putv('bs',305,1,'Db3:w:te');putv('bs',305,2,'Db2:w')
for m,n in [(306,'Cb2+Cb3'),(307,'Bb2+Db3'),(308,'Ab2+Eb3'),(309,'Db2+Db3')]:put('bs',m,n+':w')
for p in ('hn12','hn34'):
 put(p,308,'r:q F4:q:ss G4:q Bb4:q');put(p,309,'Eb5:w:se');words(p,308,'a2',4);wedge(p,308,'crescendo',4)
put('tr1',305,'Eb6:w:acc:ts');put('tr1',306,'Eb6:q:te r:q r:h');put('tr1',307,'r:h Eb5:q. Eb5:e:st');put('tr1',308,'C6:h:acc Db6:h:acc');put('tr1',309,'Eb6:w:acc')
put('tr23',305,seq('Eb5:h.:te')+tri('C5:e C5:e C5:e'))
put('tr23',306,'Ab5:q.:acc Eb5:e:st Eb5:h:ts');put('tr23',307,'Eb5:q.:te C5:e:st C5:h:ts');put('tr23',308,'C5:h:te Db5:h:acc');put('tr23',309,'Eb5:w:acc')
for m,s in {305:'Gb3+Bb3:w:te',306:'Eb3+Gb3:w',307:'Gb3+Db4:w',308:'Ab3+Cb4:w',309:'Gb3+Ab3:h F3+Ab3:h'}.items():put('tb',m,s)
for m,s in {305:'Db3:w:te',306:'Cb3:w',307:'Db3:w',308:'Eb3:w',309:'Db3:w'}.items():put('bt',m,s)
for m,n in [(305,'Db2'),(306,'Cb2'),(307,'Bb1'),(308,'Ab1'),(309,'Db2')]:put('tu',m,n+':w')
for m in (306,308):
 put('bd',m,'u:q:ls r:q r:h');put('cy',m,'u:w:ls')
 es=seq('u:e u:e u:e u:s u:s u:s u:s u:s u:s u:e u:e');es[-1]['trem']=2;put('sn',m,es)
for m in (305,307,309):put('sn',m,'u:s u:s u:s:acc u:s u:s u:s:acc u:s u:s u:e u:e u:q:tr')
for m in range(305,310):put('xy',m,'Db5:w')
for m,c in [(305,'Dbsus4'),(306,'Cbmaj7'),(307,'Gbsus2/Bb'),(308,'Abmaj7'),(309,'Cb/Db')]:
 put('pf',m,'slash:q slash:q slash:q slash:q');put('pf',m,[{'forward':True,'dur':Fraction(16)}],2);direction('pf',m,'harmony',c)
direction('pf',309,'harmony','Db',8)
put('v1',305,seq('Gb5:h:te F5:e:ts:ss')+sept('F5:t:te Gb5:t Ab5:t Bb5:t Cb6:t Db6:t Eb6:t:se')+seq('F6:q:ts'))
put('v1',306,'F6:h:te Eb6:h:ts');put('v1',307,'Eb6:h:te Db6:h');put('v1',308,'Bb5:h Cb6:h');put('v1',309,'Db6:h Ab6:h:acc')
put('v2',305,'Ab4:h. F5:q:ts');put('v2',306,'F5:h:te Eb5:h:ts');put('v2',307,'Eb5:h:te Db5:h');put('v2',308,'Bb4:h Cb5:h');put('v2',309,'Db5:h Ab5:h:acc')
put('va',305,'Gb4:h F4:h');put('va',306,'Db4:q Ab4:q Gb4:h:ts');put('va',307,'Gb4:h:te F4:h');put('va',308,'Gb4:w');put('va',309,'Ab4:w')
for p in ('vc','cb'):
 for m,n in [(305,'Db3'),(306,'Cb3'),(307,'Bb2'),(308,'Ab2')]:put(p,m,f'{n}:q. r:e {n}:q. r:e')
 put(p,309,'Db3:w')
for p in ('bs','tr1','tr23','tb','bt','tu','v1','v2','va','vc','cb'):wedge(p,308,'crescendo')
# ---- 结束：03_extend_309.py ----

# ---- 原录入段：03_extend_322.py ----
# PDF81 m310–322: final page.
SYSTEMS.update((310,318));REHEARSALS[310]='Y';FINAL_BAR=322
for p in ('bs','hn12','hn34','tr1','tr23','tb','bt','tu','v1','v2','va','vc','cb'):wedge(p,310,'stop')
for p in ('v1','v2'):
 for m in range(310,314):put(p,m,'Gb6:w'+(':te' if m>310 else '')+(':ts' if m<313 else ''))
 dynamics(p,310,'p');data[p][313][1][0].setdefault('articulations',[]).append('breath-mark')
for p,n in [('hn12','Ab4+Eb5'),('hn34','Db4+Ab4'),('tu','Cb3')]:
 for m in range(314,318):put(p,m,n+':w'+(':te' if m>314 else '')+(':ts' if m<317 else ''))
 dynamics(p,314,'mf');wedge(p,314,'diminuendo');wedge(p,315,'stop');wedge(p,317,'crescendo');wedge(p,318,'stop')
put('pf',312,'r:q r:e Gb6:e:ss F6:e Db6:e Ab5:q:ts');dynamics('pf',312,'mf',6)
put('pf',313,'Ab5:q:te Gb6:h.:se')
put('pf',314,'Db4+Gb4:w:ts');put('pf',315,'Db4+Gb4:w:te:ts')
put('pf',316,'Db4+Gb4:q:te r:e Ab5:e:ss Gb5:e F5:e Db5:q:ts');put('pf',317,'Db5:q:te Db6:h.:se')
for m in range(314,318):put('pf',m,'Cb3+Gb3:w'+(':te' if m>314 else '')+(':ts' if m<317 else ''),2)
for p,n in [('v1','Gb4'),('v2','Db4'),('va','Cb4'),('vc','Cb3'),('cb','Cb3')]:
 for m in range(314,318):put(p,m,n+':w'+(':te' if m>314 else '')+(':ts' if m<317 else ''))
 dynamics(p,314,'f');wedge(p,314,'diminuendo');wedge(p,315,'stop');dynamics(p,315,'mp');wedge(p,317,'crescendo');wedge(p,318,'stop')
put('pf',318,seq('r:h')+[{'clef':'F4'}]+seq('Db3+Ab3+Bb3+Db4:h:ts'))
put('pf',318,'r:h Gb1+Gb2:h:ts',2);dynamics('pf',318,'mp',8)
for m in (319,320,321):
 put('pf',m,'Db3+Ab3+Bb3+Db4:w:te:ts');put('pf',m,'Gb1+Gb2:w:te:ts',2)
put('pf',322,'Db3+Ab3+Bb3+Db4:q:te r:q r:h');put('pf',322,'Gb1+Gb2:q:te r:q r:h',2)
for p,n in [('v1','Db4'),('v2','Bb3'),('va','Ab3'),('vc','Gb2'),('cb','Gb2')]:
 put(p,318,f'r:h {n}:h:ts');dynamics(p,318,'mp',8)
 for m in (319,320,321):put(p,m,n+':w:te:ts')
 put(p,322,n+':q:te r:q r:h');wedge(p,319,'crescendo');wedge(p,321,'stop');wedge(p,321,'diminuendo');wedge(p,322,'stop',4)
# ---- 结束：03_extend_322.py ----


# Visual reproof 2026-12-02: confirmed against PDF pages 59–81.
VISUAL_REPROOF = [('tr1', [211], 1, {'Ab5': 'A5'}), ('hn12', [308], 1, {'G4': 'Gb4'}), ('hn34', [308], 1, {'G4': 'Gb4'})]
for _part,_bars,_staff,_mapping in VISUAL_REPROOF:
    for _bar in _bars:
        for _event in data[_part][_bar][_staff]:
            if 'pitch' in _event:
                _event['pitch'] = '+'.join(_mapping.get(_p,_p) for _p in _event['pitch'].split('+'))

# Original whole-bar accompaniment marks; retain chord symbols and instructions.
for _part,_bars in [('gt',range(152,176)),('pf',range(262,268))]:
    for _bar in _bars:
        _directions = [copy.deepcopy(_e) for _e in data[_part][_bar][1] if 'direction' in _e]
        data[_part][_bar][1] = seq('slash:w') + _directions

# Fixed endpoints are engraved as actual cross-staff glissandi.
for _bar in (11,15):
    next(_e for _e in data['hp'][_bar][1] if _e.get('pitch')=='A5')['gliss_start']=True
    next(_e for _e in data['hp'][_bar][2] if _e.get('pitch')=='G3')['gliss_stop']=True
    data['hp'][_bar][1]=[_e for _e in data['hp'][_bar][1] if not (_e.get('direction')=='words' and _e.get('value')=='gliss. ↓')]
next(_e for _e in data['hp'][77][2] if _e.get('pitch')=='G4')['gliss_start']=True
next(_e for _e in data['hp'][78][1] if _e.get('pitch')=='Bb5')['gliss_stop']=True
data['hp'][77][1]=[_e for _e in data['hp'][77][1] if not (_e.get('direction')=='words' and _e.get('value')=='gliss. ↑')]

_reproof_make_score = make_score
def make_score():
    score = _reproof_make_score()
    harp = score.find("part[@id='hp']")
    for number,bars in enumerate(((11,),(15,),(77,78)),1):
        for bar in bars:
            for slide in harp.find("measure[@number='%s']"%bar).findall('.//slide'):
                slide.set('number',str(number))
    return score

if __name__=='__main__':save_score(OUT/'03_medal-suzdal-panic.musicxml')
