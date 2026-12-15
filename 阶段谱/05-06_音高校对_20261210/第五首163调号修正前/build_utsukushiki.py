"""Manual visual transcription of 美しき人 或いは其れは; source PDF113–149.

Only CHECKPOINT bars have been transcribed. Unfinished bars are not exported.
"""
from pathlib import Path
exec((Path(__file__).parent/'musicxml_core.py').read_text())
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'中间产物/录入中';SONG_ID=5
TITLE='美しき人 或いは其れは'
CREATORS=[('lyricist','Kanata NAKAMURA'),('composer','Yoshiaki FUJISAWA'),('arranger','Yoshiaki FUJISAWA'),('arranger','Scored by Hinako YOKOUCHI')]
N=328;CHECKPOINT=10;BASE_KEY=1;TIMPANI_KEY_CHANGES=True
DESCRIPTION='Manual visual transcription in progress. Only the explicitly reviewed opening measures are exported; this is not the complete score.'
PARTS=[]
def part(pid,name,short,clefs=['G2'],key=1,program=1,tr=None):PARTS.append((pid,name,short,clefs,key,program,tr))
for i in (1,2):part(f'fl{i}',f'Flute {i}',f'Fl.{i}',program=74)
for i in (1,2):part(f'ob{i}',f'Oboe {i}',f'Ob.{i}',program=69)
for i in (1,2):part(f'cl{i}',f'Clarinet {i} in B♭',f'Cl.{i}',key=3,program=72,tr=(-1,-2,0))
for i in (1,2):part(f'bs{i}',f'Bassoon {i}',f'Bsn.{i}',['F4'],program=71)
for pid,name in [('hn12','Horn 1,2 in F'),('hn34','Horn 3,4 in F')]:part(pid,name,'Hrn.'+('1,2' if pid=='hn12' else '3,4'),key=2,program=61,tr=(-4,-7,0))
for i in (1,2,3):part(f'tr{i}',f'Trumpet {i} in B♭',f'Trp.{i}',key=3,program=57,tr=(-1,-2,0))
for i in (1,2):part(f'tb{i}',f'Trombone {i}',f'Trb.{i}',['F4'],program=58)
part('bt','Bass Trombone','B.Trb.',['F4'],program=58)
part('tu','Tuba','Tub.',['F4'],program=59)
part('ti','Timpani','Timp.',['F4'],program=48)
part('bd','Bass Drum / Crash Cymbals','B.D.',['percussion'],None,117)
part('bells','Tubular Bells / Snare Drum','T.Bells',program=15)
part('cy','Suspended Cymbal / Tambourine','S.Cym.',['percussion'],None,120)
part('xy','Glockenspiel / Xylophone / Tam-tam','Glock.',program=10,tr=(0,0,2))
part('hp','Harp','Hp.',['G2','F4'],program=47)
part('pf','Piano','Pf.',['G2','F4'])
part('gt','Electric Guitar','E.Gt.',program=30,tr=(0,0,-1))
part('vo1','Vocal 1（天堂真矢）','Vo.1',program=54)
part('vo2','Vocal 2（西條クロディーヌ）','Vo.2',program=54)
part('v1','Violin I','Vln.I',program=49);part('v2','Violin II','Vln.II',program=49)
part('va','Viola','Vla.',['C3'],program=49);part('vc','Violoncello','Vc.',['F4'],program=49)
part('cb','Contrabass','Cb.',['F4'],program=49,tr=(0,0,-1))
GROUP_START={0:('Woodwinds',1),8:('Brass',2),17:('Percussion',3),25:('Vocals',4),27:('Strings',5)}
GROUP_END={7:1,16:2,21:3,26:4,31:5}
TIME_CHANGES={1:(4,4)};KEY_CHANGES={1:1,9:-3};TEMPOS={1:75};REHEARSALS={3:'A'};SYSTEMS={1}
PERCUSSION_MIDI={'bd':36,'cy':57};FINAL_BAR=None
# None distinguishes unreviewed measures from a verified full-measure rest.
data={p[0]:{m:{st:[] for st in range(1,len(p[3])+1)} for m in range(1,N+1)} for p in PARTS}
REVIEWED_PAGES={113:(1,10)}
def clef(pid,m,c,st=1):data[pid][m][st].insert(0,{'clef':c,'dur':0})
# PDF113 / printed112: opening mm1–10. Two initial bars are real rests.
words('fl1',1,'1st Start')
put('vc',3,'r:q E3:h.:ts');dynamics('vc',3,'p',4);wedge('vc',3,'crescendo',4);wedge('vc',4,'stop',16)
for m in range(4,9):put('vc',m,'E3:w:ts:te' if m<8 else 'E3:w:te')
for m,n in [(5,'B3'),(6,'A#3'),(7,'F3'),(8,'C#4')]:put('va',m,n+':w')
dynamics('va',5,'mp')
for m in (6,7,8):put('v1',m,'E6:w'+(':ts' if m==6 else ':te:ts' if m==7 else ':te'))
dynamics('v1',6,'p');wedge('v1',7,'crescendo');wedge('v1',8,'stop',16)
for p,first,second in [
 ('ob1','G5 F#5 A4 Bb4','Db5 E5 A5 Bb5'),
 ('ob2','E5 D#5 F#4 G4','A#4 C#5 F#5 G5'),
 ('cl1','A5 G#5 B4 C5','Eb5 F#5 B5 C6'),
 ('cl2','F#5 E#5 G#4 A4','C#5 D#5 G#5 A5')]:
 for m,ns in [(7,first),(8,second)]:
  a,b,c,d=ns.split();es=join(tri(f'{a}:s:ss {b}:s {c}:s'),seq(f'{d}:e:se r:q r:h'));put(p,m,es)
 dynamics(p,7,'mp')
words('ob2',6,'Oboe');words('cl2',6,'Clarinet')
for p,n in [('bs1','G2'),('bs2','Eb2'),('hn12','D3'),('hn34','D3'),('tb1','G2'),('tb2','G2'),('bt','G2'),('tu','G1'),('vc','Eb2+G2'),('cb','G2')]:
 put(p,9,n+':w:ts');put(p,10,n+':w:te');dynamics(p,9,'mp')
for p,label in [('hn12','2.'),('hn34','4.')]:clef(p,9,'F4');words(p,9,label)
words('vc',9,'div.')
put('v1',9,'G6:w');put('v1',10,'F#6:w');dynamics('v1',9,'mp')
for m in (9,10):put('v2',m,'G4:q:st G4:q:st G4:q:st G4:q:st')
wedge('v2',9,'crescendo');wedge('v2',9,'stop',16);dynamics('v2',10,'mp');wedge('v2',10,'diminuendo',4);wedge('v2',10,'stop',16)
put('va',9,join(tri('Bb3:q:ss Ab3:q Bb3:q:se'),tri('D3:q:ss Bb3:q D3:q:se')))
put('va',10,join(tri('Ab3:q:ss G3:q Ab3:q:se'),tri('C#3:q:ss Ab3:q C#3:q:se')))
wedge('va',9,'crescendo');wedge('va',9,'stop',16);dynamics('va',10,'mf');wedge('va',10,'diminuendo');wedge('va',10,'stop',16)

# PDF114 / printed113, mm11–29; omitted staves are verified tacet.
KEY_CHANGES[9]=-2;KEY_CHANGES[14]=-3
REVIEWED_PAGES[114]=(11,29);SYSTEMS.update({11,19});REHEARSALS[16]='B';TEMPOS[19]=141
TIME_CHANGES.update({21:(2,4),22:(4,4),29:(2,4),30:(4,4)})
for m in (9,10):
 for e in data['va'][m][1]:
  if 'pitch' in e:e['pitch']=e['pitch'].replace('Ab3','A3')
for p,n in [('bs1','G2'),('bs2','Eb2'),('hn12','D3'),('hn34','D3'),('tb1','G2'),('tb2','G2'),('bt','G2'),('tu','G1'),('vc','Eb2+G2'),('cb','G2')]:
 next(e for e in data[p][10][1] if 'pitch' in e)['tie_start']=True
 put(p,11,n+':w:ts:te');put(p,12,n+':w:te')
 wedge(p,12,'diminuendo',8 if p!='vc' else 12);wedge(p,12,'stop',16)
for p in ('hn12','hn34'):data[p][12][1].append({'clef':'G2','dur':0})
put('v1',11,'C#6:w');put('v1',12,'F6:w');wedge('v1',12,'diminuendo',8);wedge('v1',12,'stop',16)
put('v2',11,'G4:q:st G4:q:st G4:q:st G4:q:st');wedge('v2',11,'crescendo');wedge('v2',11,'stop',16)
put('v2',12,'B4:q:st B4:q:st B4:q:st B4:q:st');wedge('v2',12,'diminuendo');wedge('v2',12,'stop',16)
put('va',11,join(tri('G3:q:ss F#3:q G3:q:se'),tri('C#3:q:ss G3:q C#3:q:se')))
put('va',12,join(tri('Gb3:q:ss F3:q Gb3:q:se'),tri('A3:q:ss Gb3:q F3:q:se')))
for m,t in [(11,'crescendo'),(12,'diminuendo'),(13,'crescendo')]:wedge('va',m,t);wedge('va',m,'stop',16)
for p in ('va','vc'):put(p,13,join(tri('F#3:q:ss E3:q F#3:q:se'),tri('A3:q:ten C4:q:ten E4:q:ten')))
words('vc',13,'unis.');wedge('vc',13,'crescendo');wedge('vc',13,'stop',16)
put('va',14,'r:h F#3:h:ts');put('va',15,'F#3:w:te');dynamics('va',14,'mp',8);wedge('va',15,'crescendo');wedge('va',15,'stop',16)
put('vc',14,'r:q D2+Ab2:h.:ts');put('vc',15,'D2+Ab2:w:te');words('vc',14,'div.',4);dynamics('vc',14,'mp',4)
put('cb',14,'Ab2:w:ts');put('cb',15,'Ab2:w:te');dynamics('cb',14,'mp')
for p in ('vc','cb'):wedge(p,15,'crescendo',4);wedge(p,15,'stop',16)
put('cl2',14,'r:q E3:s:ss F#3:s G3:s A3:s Bb3:q. E4:e')
put('cl2',15,'G3:e Bb3:e C4:e G#4:e E4:h:se');dynamics('cl2',14,'mp',4);words('cl2',14,'Bass Clarinet');wedge('cl2',15,'crescendo',8);wedge('cl2',15,'stop',16)
TRANSPOSE_CHANGES['cl2',14]=(-1,-2,-1)
put('v1',15,'r:h F4:h');wedge('v1',15,'crescendo',8);wedge('v1',15,'stop',16)
put('v2',15,'C4:w');dynamics('v2',15,'mp');wedge('v2',15,'crescendo');wedge('v2',15,'stop',16)
put('v1',16,join(seq('r:h E5+G5+Db6:q:acc'),sext('r:e r:s C6:s:st E6:s:st A5:s:st')))
words('v1',16,'solo',8);dynamics('v1',16,'ff',8)
put('v1',17,'r:e G#3:e:ss G#3:e G#3:t A3:t B3:t C4:t E4:e:ss D#4:e:se A#4:q:ts')
put('v1',18,'A#4:w:te');wedge('v1',18,'diminuendo',4);wedge('v1',18,'stop',16)
for p,n in [('v1','F#4'),('v2','D4'),('va','Bb3')]:
 put(p,19,n+':h:ts '+n+':h:te:ts:tr');put(p,20,n+':w:te:ts:tr');put(p,21,n+':h:te:tr')
 dynamics(p,19,'fp');wedge(p,19,'diminuendo',4);wedge(p,19,'stop',8);wedge(p,19,'crescendo',12);wedge(p,21,'stop',8)
words('v1',19,'tutti')
for p,n in [('va','Ab3'),('vc','Ab2'),('cb','Ab2')]:
 for m in range(24,29):put(p,m,n+':w'+(':ts' if m==24 else ':te' if m==28 else ':te:ts')+(':tr' if p!='cb' else ''))
 dynamics(p,24,'mf');wedge(p,28,'crescendo');wedge(p,28,'stop',16)
for p in ('bs1','bs2','tb1','tb2','bt'):
 put(p,24,'r:h Ab2:h');put(p,25,'Eb3:w:ts');put(p,26,'Eb3:q:te r:q Ab2:h');put(p,27,'D3:w:ts');put(p,28,'D3:w:te')
 dynamics(p,24,'mf',8);wedge(p,27,'diminuendo');wedge(p,27,'stop',12);wedge(p,28,'crescendo');wedge(p,28,'stop',16)
for p in ('hn12','hn34'):
 put(p,24,'r:h Eb3+Eb4:h');put(p,25,'Bb3+Bb4:w:ts');put(p,26,'Bb3+Bb4:q:te r:q Eb3+Eb4:h');put(p,27,'A3+A4:w:ts');put(p,28,'A3+A4:w:te')
 dynamics(p,24,'mf',8);wedge(p,27,'diminuendo');wedge(p,27,'stop',12);wedge(p,28,'crescendo');wedge(p,28,'stop',16)
put('ti',29,'D3:h');data['ti'][29][1][0]['trill']=True;dynamics('ti',29,'mp');wedge('ti',29,'crescendo');wedge('ti',29,'stop',8)
put('bd',29,'u:h:tr');dynamics('bd',29,'mp');wedge('bd',29,'crescendo');wedge('bd',29,'stop',8);words('bd',29,'Bass Drum')
CHECKPOINT=29

# PDF115 / printed114, mm30–35.
REVIEWED_PAGES[115]=(30,35);SYSTEMS.add(30);REHEARSALS[30]='C'
TRANSPOSE_CHANGES['fl2',32]=(0,0,1);TRANSPOSE_CHANGES['cl2',32]=(-1,-2,0)
words('fl2',32,'Piccolo');words('cl2',32,'Clarinet')
for p,octave in [('fl1',6),('fl2',5),('v1',6)]:
 for m,s in [(32,f'Eb{octave}:h:ss G{octave-1}:h'),(33,f'D{octave}:h Gb{octave-1}:h:se'),(34,f'Eb{octave}:h:ss Bb{octave-1}:h'),(35,f'G{octave}:h F{octave}:h:se')]:put(p,m,s)
 dynamics(p,32,'f')
words('v1',32,'espress.')
for p,seqs in [('ob1',['Eb5:w:ts','Eb5:w:te','Gb5:w:ss','Bb5:w:se']),('ob2',['C5:w:ts','C5:w:te','Eb5:w:ss','Gb5:w:se']),('cl1',['A4:w:ss','Ab4:w:se','C5:w:ss','F5:w:se']),('cl2',['D4:w:ts','D4:w:te','F4:w:ts','F4:w:te'])]:
 for m,s in enumerate(seqs,32):put(p,m,s)
 dynamics(p,32,'mf')
for p,a,b in [('bs1','C3','Bb2'),('bs2','C2','Eb2'),('tb1','G3','Gb3'),('tb2','Eb3','Eb3'),('bt','G2','Bb2'),('tu','C2','Eb2'),('ti','C3','Eb3'),('vc','G2+C3','Bb2+Eb3'),('cb','C3','Eb3')]:
 for m,n in [(30,a),(32,a),(34,b)]:put(p,m,f'{n}:q:acc:ten r:q r:h')
 dynamics(p,30,'f')
for p,n in [('tr1','Eb5'),('tr2','A4'),('tr3','F4')]:put(p,30,f'{n}:q:acc:ten r:q r:h');dynamics(p,30,'f')
def horn_ost(n,first=None,accent=False):
 return join(seq((first or n)+(':q:acc:ten' if accent else ':q:st')),tri(' '.join([n+':e:st']*3)),seq(n+':q:st'),tri(' '.join([n+':e:st']*3)))
for m in range(30,36):
 put('hn12',m,horn_ost('D4+Bb4' if m<33 else 'Db4+Bb4',accent=m in (30,32,34)))
 n='G4' if m<34 else 'F4';put('hn34',m,horn_ost(n,'Bb3+'+n if m in (30,32,34) else None,m in (30,32,34)))
for p in ('hn12','hn34'):dynamics(p,30,'f');dynamics(p,30,'mf',4);words(p,32,'simile')
for m in (30,32,34):words('hn34',m,'3.',4)
put('bd',30,'u:q:te:acc r:q r:h');data['bd'][29][1][0]['tie_start']=True;dynamics('bd',30,'f')
put('cy',31,'r:h u:h:tr:ts');put('cy',32,'u:q:te r:q r:h');dynamics('cy',31,'mp',8);dynamics('cy',32,'f');wedge('cy',31,'crescendo',8);wedge('cy',31,'stop',16);words('cy',31,'Suspended Cymbal',8)
put('hp',31,seq('r:h C3:e')+[{'forward':True,'dur':6}],2);data['hp'][31][2][1]['gliss_start']=True
put('hp',32,'C5:e r:e r:q r:h');data['hp'][32][1][0]['gliss_stop']=True
dynamics('hp',31,'mp',8,2);wedge('hp',31,'crescendo',8,2);wedge('hp',31,'stop',16,2);dynamics('hp',32,'f')
put('vo2',31,'r:h r:q C4:q');lyrics('vo2',31,['ぶ'])
put('vo2',32,join(seq('G4:h.'),tri('C4:q C4:e')));lyrics('vo2',32,['たい','び','と'])
put('vo2',33,join(seq('Gb4:h.'),tri('Eb4:e Eb4:e Eb4:e')));lyrics('vo2',33,['よ','お','れ','さ'])
put('vo2',34,join(seq('Bb4:h Bb4:q'),tri('Bb4:q Gb4:e')));lyrics('vo2',34,['ま','を','よん','だ'])
put('vo2',35,'Ab4:h. r:q');lyrics('vo2',35,['か'])
put('vo1',35,'r:h r:q Gb4:q');lyrics('vo1',35,['こ'])
for m in range(30,36):
 n='Eb4+G4' if m<33 else 'Eb4+Gb4';put('v2',m,join(*[tri(' '.join([n+':e:st']*3)) for _ in range(4)]))
 n='C4' if m<34 else 'Bb3';put('va',m,join(*[tri(' '.join([n+':e:st']*3)) for _ in range(4)]))
for p in ('v2','va'):dynamics(p,30,'f');words(p,30,'stacc.')
words('v2',30,'div.')
for p in ('vc','cb'):
 put(p,31,join(seq('r:q G3:q:acc:ts G3:q:te:ts'),tri('G3:e:te Eb3:e:st D3:e:st')))
 put(p,33,join(seq('r:q C3:q:acc Gb2:q:acc'),tri('C3:e:st C3:e:st D3:e:st')))
 put(p,35,join(seq('r:q Gb2:q:acc Eb3:q:acc'),tri('Gb3:e:st F3:e:st Eb3:e:st')))
for m in (30,32,34):words('vc',m,'div.')
for m in (31,33,35):words('vc',m,'unis.',4)
# The repeated G-sharps in m17 are tied; their surrounding phrase remains slurred.
put('v1',17,'r:e G#3:e:ss:ts G#3:e:te:ts G#3:t:te A3:t B3:t C4:t:se E4:e:ss D#4:e:se A#4:q:ts')
CHECKPOINT=35

# PDF116 / printed115, mm36–41.
REVIEWED_PAGES[116]=(36,41);SYSTEMS.add(36)
for p,o in [('fl1',6),('fl2',5),('v1',6)]:
 for m,s in [(36,f'Db{o}:h:ss F{o-1}:h'),(37,f'C{o}:h E{o-1}:h:se'),(38,f'C{o}:h:ss F{o}:h'),(39,f'A{o}:w:se')]:put(p,m,s)
for p,ns in [('ob1',['Bb5','E5','F5','C6']),('ob2',['F5','Db5','C5','Ab5']),('cl1',['Eb5','C5','G4','D5']),('cl2',['C5','Gb4','D4','G4'])]:
 for m,n in enumerate(ns,36):put(p,m,n+':w'+(':ss' if m%2==0 else ':se'))
for p,a,b in [('bs1','Db3','C3'),('bs2','Bb2','F2'),('tb1','F3','F3'),('tb2','Db3','C3'),('bt','Bb2','Ab2'),('tu','Bb1','F1'),('ti','Bb2','F2'),('vc','Bb2','F2'),('cb','Bb2','F2')]:
 for m,n in [(36,a),(38,b)]:put(p,m,f'{n}:q:acc:ten r:q r:h')
for m,n in [(36,'C4+Ab4'),(37,'B3+Ab4'),(38,'C4+G4'),(39,'C4+G4')]:put('hn12',m,horn_ost(n,accent=m in (36,38)))
for m,n,first in [(36,'F4','Ab3+F4'),(37,'F4',None),(38,'Eb4','G3+Eb4'),(39,'Eb4',None)]:put('hn34',m,horn_ost(n,first,m in (36,38)))
for m in (36,38):words('hn34',m,'3.',4)
for p,n in [('bs1','D3'),('bs2','D3'),('tb1','D3'),('tb2','D3'),('bt','D3'),('tu','D2'),('ti','D3'),('vc','D3'),('cb','D3')]:put(p,40,f'r:h {n}:q:acc:st r:q')
for p in ('bs1','bs2'):put(p,41,join(seq('r:h'),tri('G2:e:acc:st C3:e:ss Bb2:e'),tri('Ab2:e G2:e F2:e:se')))
for p,o in [('tb1',2),('tb2',2),('bt',2),('tu',1)]:put(p,41,join(seq('r:q'),tri(f'G{o}:e:st G{o}:e:st Ab{o}:e:st'),seq(f'G{o}:q:st r:q')))
put('ti',41,join(seq('r:q'),tri('G2:e:acc G2:e:acc G2:e:acc'),seq('G2:q:acc r:q')))
for p,ns in [('hn34',('D5','D4','A4','A3')),('tr1',('A5','A4','E5','E4')),('tr2',('A5','A4','E5','E4')),('tr3',('A5','A4','E5','E4'))]:
 a,b,c,d=ns;put(p,40,f'{a}:q {b}:q r:q {c}:q');put(p,41,f'{d}:q r:q r:h');dynamics(p,40,'f')
words('hn34',40,'4.')
put('vo1',36,'F4:h. Bb3:q');lyrics('vo1',36,['の','わ'])
put('vo1',37,join(seq('E4:q:ts'),tri('E4:q:te E4:e'),seq('Db4:q'),tri('Db4:e Db4:e Db4:e')));lyrics('vo1',37,['た','','し','が','あ','く','ま'])
put('vo1',38,join(seq('Ab4:h.'),tri('F4:q F4:e')));lyrics('vo1',38,['を','よ','ぶ'])
put('vo1',39,'C5:w');lyrics('vo1',39,['と'])
for m,n in [(36,'Db4+F4'),(37,'Db4+E4'),(38,'F4+Ab4'),(39,'F4+Ab4')]:put('v2',m,join(*[tri(' '.join([n+':e:st']*3)) for _ in range(4)]))
for m,n in [(36,'Bb3'),(37,'Bb3'),(38,'C4'),(39,'C4')]:put('va',m,join(*[tri(' '.join([n+':e:st']*3)) for _ in range(4)]))
for p in ('vc','cb'):
 put(p,37,join(seq('r:q E3:q:acc Db3:q:acc'),tri('C3:e:st Bb2:e:st Ab2:e:st')))
 put(p,39,'r:q F2:q:acc C3:q:acc F3:q:acc')
 put(p,41,join(seq('r:q'),tri('G2:e:st G2:e:st Ab2:e:st'),tri('G2:e:st C3:e Bb2:e'),tri('Ab2:e G2:e F2:e')))
for p,a,b,c,d in [('v1','G6','G5','D6','D5'),('v2','G5','G4','D5','D4'),('va','G4','G3','D4','D3')]:
 put(p,40,f'{a}:q:acc {b}:q:acc r:q {c}:q:acc');put(p,41,f'{d}:q:acc r:q r:h')
words('v2',40,'unis.');wedge('v1',39,'diminuendo');wedge('v1',39,'stop',4);wedge('v1',39,'crescendo',4);wedge('v1',39,'stop',16)
CHECKPOINT=41

# PDF117 / printed116, mm42–47.
REVIEWED_PAGES[117]=(42,47);SYSTEMS.add(42)
def dotted_trip(p,m,n):put(p,m,join(seq(n+':h.'),tri(n+':q '+n+':e')))
for p,n in [('ob1','G5'),('cl1','D5'),('cl2','A4'),('hn12','B3+D4'),('hn34','B3+D4')]:dotted_trip(p,42,n);dynamics(p,42,'f')
for p,a,b in [('ob1','Bb5','Ab5'),('cl1','D5','D5'),('cl2','C5','Bb4'),('hn12','C4+F4','C4+Eb4'),('hn34','C4+F4','C4+Eb4')]:put(p,43,f'{a}:h {b}:h')
for p,n in [('ob1','Eb5'),('cl1','D5'),('cl2','B4'),('hn12','E4+G4'),('hn34','E4+G4')]:dotted_trip(p,44,n)
for p,a,b in [('ob1','D5','G5'),('cl1','C#5','Eb5'),('cl2','A4','C#5'),('hn12','E4+G#4','A4+D5'),('hn34','E4+G#4','F4+D5')]:
 put(p,45,f'{a}:h {b}:h');wedge(p,45,'crescendo',8);wedge(p,45,'stop',16)
for p in ('hn12','hn34'):dynamics(p,45,'fp',8)
for p,n in [('tr1','E5'),('tr2','C#5'),('tr3','A4')]:put(p,45,'r:h '+n+':h');dynamics(p,45,'fp',8);wedge(p,45,'crescendo',8);wedge(p,45,'stop',16)
for p in ('bs1','bs2','vc','cb'):
 for m,s in [(42,'E2:q:acc C3:q:acc G2:q:acc E2:q:acc'),(43,'F2:q:acc Ab2:q:acc C3:q:acc F3:q:acc'),(44,'F#3:q:acc C3:q:acc A2:q:acc F#2:q:acc'),(45,'G2:q:acc D3:q:acc G3:q:acc D3:q:acc')]:put(p,m,s)
for p in ('fl1','fl2','ob2','v1'):
 put(p,46,'C6:q:acc G5:q:acc Ab5:q:acc F5:q:acc');put(p,47,'G5:q:acc Eb5:q:acc F5:q:acc C5:q:acc')
for p,ns in [('cl1',('D5','C#5','D5','Bb4')),('cl2',('F4','E4','D4','D4')),('bs1',('G3','F3','G3','F3')),('bs2',('C3','D3','Eb3','Ab2')),('hn12',('Bb4+D5','A4+C5','Bb4+D5','Bb4+Eb5')),('hn34',('G4+D5','F#4+C5','G4+D5','G4+Eb5')),('tr1',('F5','E5','F5','D5')),('tr2',('D5','C#5','D5','Bb4')),('tr3',('A4','G4','A4','G4')),('tb1',('C4','B3','C4','C4')),('tb2',('Eb3','F3','G3','F3')),('bt',('G2','D3','Eb3','C3')),('tu',('C2','D2','Eb2','Ab1')),('ti',('C3','C3','C3','C3')),('va',('G3+Eb4','B3+D4','C4+Eb4','F3+C4')),('vc',('G2+Eb3','D3+A3','Eb3+G3','Ab2+C3')),('cb',('C3','D3','Eb3','Ab2'))]:
 a,b,c,d=ns
 for m,x,y in [(46,a,b),(47,c,d)]:put(p,m,f'{x}:q:acc:ten r:q {y}:q:acc:ten r:q')
 if p not in ('va','vc','cb'):dynamics(p,46,'f')
for p in ('va','vc'):words(p,46,'div.')
put('cy',45,'r:h u:h:tr:ts');put('cy',46,'u:q:te r:q r:h');dynamics('cy',45,'mp',8);wedge('cy',45,'crescendo',8);wedge('cy',45,'stop',16);dynamics('cy',46,'f')
put('hp',46,join(seq('r:q'),tri('C4:e:ss G4:e Eb5:e:se'),seq('r:q'),tri('D4:e:ss A4:e F5:e:se')))
put('hp',46,join(tri('C3:e:ss Eb3:e G3:e:se'),seq('r:q'),tri('D3:e:ss F3:e Bb3:e:se'),seq('r:q')),2);dynamics('hp',46,'f')
put('hp',47,seq('Eb3:e')+[{'forward':True,'dur':14}],2);words('hp',47,'gliss. ad lib. ↑↓');wedge('hp',47,'crescendo');wedge('hp',47,'stop',8);wedge('hp',47,'diminuendo',8);wedge('hp',47,'stop',16)
put('vo2',42,'G4:h C4:q C4:q');lyrics('vo2',42,['そ','の','しゅう'])
put('vo2',43,join(seq('Ab4:q:ts'),tri('Ab4:q:te C4:e'),seq('C4:q C4:q')));lyrics('vo2',43,['ちゃ','','く','に','み'])
put('vo2',44,'A4:h D4:q C5:q');lyrics('vo2',44,['ち','た','た'])
put('vo2',45,join(tri('B4:e C5:e B4:e:ts'),seq('B4:h:te G4:q')));lyrics('vo2',45,['ま','し','い','','じ'])
put('vo1',45,'r:h r:q G4:q');lyrics('vo1',45,['じ'])
for p in ('vo1','vo2','v2'):
 put(p,46,'C5:q G4:q Ab4:q F4:q');put(p,47,'G4:q Eb4:q F4:q C4:q')
 if p.startswith('vo'):lyrics(p,46,['ご','く','の','そ']);lyrics(p,47,['こ','を','て','ら'])
 else:
  for m in (46,47):
   for e in data[p][m][1]:e['art']='accent'
for m,lo,hi in [(42,'C4:e:ss G4:e E5:e:se','Bb5:e:ss E6:e Bb5:e:se'),(43,'C4:e:ss Ab4:e F5:e:se','C6:e:ss F6:e C6:e:se'),(44,'C4:e:ss F#4:e Eb5:e:se','C6:e:ss F#6:e C6:e:se')]:put('v1',m,join(seq('r:q'),tri(lo),seq('r:q'),tri(hi)))
put('v1',45,join(seq('r:q'),tri('B3:e:ss G4:e F5:e:se'),tri('Eb4:e:ss F4:e A4:e:se'),tri('C5:e:ss F5:e A5:e:se')))
for m,a,b in [(42,'G4:e:ss E5:e Bb5:e:se','E4:e:ss Bb4:e G5:e:se'),(43,'Ab4:e:ss F5:e C6:e:se','F4:e:ss C5:e Ab5:e:se'),(44,'E4:e:ss A4:e F#5:e:se','E4:e:ss C5:e A5:e:se')]:put('v2',m,join(tri(a),seq('r:q'),tri(b),seq('r:q')))
put('v2',45,join(tri('Ab4:e:ss E5:e A5:e:se'),seq('r:q'),tri('G4:e:ss Ab4:e C5:e:se'),tri('F4:e:ss Ab4:e C5:e:se')))
put('va',42,'G3:h:ss Bb3:h:se');put('va',43,'Bb3:h:ss Ab3:h:se');put('va',44,'A3:h G#3:q:ss Bb3:q:se');put('va',45,'C4:q:ss A3:q:se Eb4:h');wedge('va',45,'crescendo',8);wedge('va',45,'stop',16)
CHECKPOINT=47

# PDF118 / printed117, mm48–53.
REVIEWED_PAGES[118]=(48,53);SYSTEMS.add(48);REHEARSALS[51]='D'
scale48=join(sext('B4:s:ss C5:s D5:s Eb5:s F5:s G5:s'),sext('A5:s B5:s C6:s D6:s Eb6:s F6:s:se'))
for p in ('fl1','fl2','v1'):
 put(p,48,join(tri('D5:e:ss Eb5:e D5:e:ts'),seq('D5:q:te:se'),scale48));dynamics(p,48,'mf',8);wedge(p,48,'crescendo',8);wedge(p,48,'stop',16)
for p in ('fl1','fl2'):put(p,49,'G6:q:acc:st r:q r:h');dynamics(p,49,'f')
put('ob1',48,join(seq('r:h r:q'),sext('A4:s:ss B4:s C5:s D5:s Eb5:s F5:s:se')))
put('ob2',48,join(tri('D5:e:ss Eb5:e D5:e:ts'),seq('D5:q:te:se r:q'),sext('A4:s:ss B4:s C5:s D5:s Eb5:s F5:s:se')))
for p in ('ob1','ob2'):dynamics(p,48,'mf',12);wedge(p,48,'crescendo',12);wedge(p,48,'stop',16);put(p,49,'G5:q:acc:st r:q r:h');dynamics(p,49,'f')
for p,n in [('cl1','G#4'),('cl2','D4'),('bs1','D3'),('bs2','F#2'),('tb1','D3'),('tb2','D3'),('bt','F#2'),('tu','F#1'),('ti','D3'),('va','D3+A3'),('vc','F#2'),('cb','F#2')]:
 put(p,48,n+':w'+(':tr' if p in ('va','vc','cb') else ''));dynamics(p,48,'sfz');dynamics(p,48,'mp');wedge(p,48,'crescendo',4);wedge(p,48,'stop',16)
data['ti'][48][1][0]['trill']=True;words('vc',48,'unis.')
for p in ('hn12','hn34'):
 put(p,48,'r:q A4:h.');dynamics(p,48,'sfz',4);dynamics(p,48,'mp',4);wedge(p,48,'crescendo',12);wedge(p,48,'stop',16)
putv('hn12',48,2,'r:h E4:h');putv('hn34',48,2,'r:h r:q C#4:q')
for p,off in [('hn12',8),('hn34',12)]:dynamics(p,48,'sfz',off);dynamics(p,48,'mp',off)
for p,n in [('cl1','A4'),('cl2','C#4'),('bs1','D3'),('bs2','G2'),('hn12','F#4+D5'),('hn34','D4+A4'),('tr1','A5'),('tr2','E5'),('tr3','C#5'),('tb1','D3'),('tb2','B2'),('bt','G2'),('tu','G1'),('ti','G2'),('va','D3+B3'),('vc','D2+G2'),('cb','G2')]:put(p,49,n+':q:acc:st r:q r:h');dynamics(p,49,'f')
words('vc',49,'div.')
put('ti',50,'G2:w');data['ti'][50][1][0]['trill']=True;dynamics('ti',50,'p');wedge('ti',50,'crescendo',8);wedge('ti',50,'stop',16)
for p,n in [('bs1','C3'),('bs2','C2'),('hn12','B3+G4'),('hn34','G3+D4'),('tr1','D5'),('tr2','A4'),('tr3','F4'),('tb1','C4'),('tb2','Eb3'),('bt','G2'),('tu','C2'),('ti','C3'),('vc','C2+G2+Eb3'),('cb','C3')]:put(p,51,n+':q:acc:ten r:q r:h');dynamics(p,51,'f')
for p,n in [('fl1','G5'),('fl2','D5'),('ob1','Eb5'),('ob2','C5'),('cl1','A4'),('cl2','D4')]:
 t=tri(' '.join([n+':e:st']*3));put(p,52,join(seq('r:q'),t,seq(n+':q:st'),t));put(p,53,join(seq(n+':q:st'),t,t,t));dynamics(p,52,'mf',4)
for p in ('hn12','hn34'):
 put(p,52,'r:h Bb4:h');put(p,53,'A4:h G4:h');dynamics(p,52,'mf',8)
words('hn12',52,'a2',8);words('hn34',52,'3.',8)
for p in ('vo1','vo2'):put(p,48,join(tri('D4:e Eb4:e D4:e:ts'),seq('D4:h.:te')));lyrics(p,48,['す','の','さ',''])
put('vo2',49,'G4:h G4:h:ts');lyrics('vo2',49,['そ','の'])
put('vo2',50,join(seq('G4:h.:te'),tri('F4:e Eb4:e D4:e')));lyrics('vo2',50,['','た','ま','し'])
put('vo2',51,'C4:q r:q r:h');lyrics('vo2',51,['い'])
put('vo1',51,'r:h r:q C4:q');lyrics('vo1',51,['さい'])
put('vo1',52,join(seq('G4:h G4:q'),tri('Eb4:e Eb4:e Eb4:e')));lyrics('vo1',52,['こう','の','き','ら','め'])
put('vo1',53,'C5:h. r:q');lyrics('vo1',53,['き'])
put('vo2',53,join(seq('r:h r:q'),tri('C4:q C4:e')));lyrics('vo2',53,['と','わ'])
put('v2',48,join(tri('D4:e:ss Eb4:e D4:e:ts'),seq('D4:q:te:se'),sext('B3:s:ss C4:s D4:s Eb4:s F4:s G4:s:se'),sext('A4:s:ss B4:s C5:s D5:s Eb5:s F5:s:se')));dynamics('v2',48,'mf',8);wedge('v2',48,'crescendo',8);wedge('v2',48,'stop',16)
for p,n in [('v1','G6'),('v2','G5')]:
 put(p,49,n+':w:acc:ts');put(p,50,n+':h:te r:h');dynamics(p,49,'fp');wedge(p,49,'crescendo',4);wedge(p,50,'stop',8)
put('v1',52,'r:h G5:h');put('v1',53,'F5:h Eb5:h')
for m in range(51,54):
 put('v2',m,join(*[tri('G4+C5:e:st G4+C5:e:st G4+C5:e:st') for _ in range(4)]));put('va',m,join(*[tri('Eb4:e:st Eb4:e:st Eb4:e:st') for _ in range(4)]))
for p in ('v2','va'):dynamics(p,51,'f');words(p,51,'stacc.')
words('v2',51,'div.');words('va',51,'unis.');words('vc',52,'unis.')
for p,n in [('vc','C3'),('cb','C4')]:
 put(p,52,n+':h:ss G3:h:ts');put(p,53,'G3:q:te:se F3:q:ss C3:q G3:q:se')
CHECKPOINT=53

# PDF119 / printed118, mm54–60.
REVIEWED_PAGES[119]=(54,60);SYSTEMS.add(54);TEMPOS[58]=138
for p,n in [('fl1','G5'),('fl2','D5'),('ob1','Eb5'),('ob2','C5'),('cl1','G#4'),('cl2','B3')]:
 t=tri(' '.join([n+':e:st']*3));put(p,54,join(seq('r:q'),t,seq(n+':q:st'),t));put(p,55,join(seq(n+':q:st'),t,t,t))
for p in ('hn12','hn34'):put(p,54,'r:h Bb4:h');put(p,55,'C5:h C#5:h')
for p in ('fl1','fl2','ob1','ob2'):put(p,56,'r:q F#5:q:acc E5:q:acc A5:q:acc');dynamics(p,56,'f',4)
for p in ('fl1','fl2','ob1','ob2'):put(p,57,join(seq('B5:q:acc'),tri('r:e C6:e A5:e'),seq(('F#5' if p=='ob2' else 'B5')+':h:acc')))
for p in ('cl1','cl2','tr1','tr2','tr3'):put(p,56,'r:q G#4:q:acc F#4:q:acc B4:q:acc');dynamics(p,56,'f',4)
for p,last in [('cl1','E5'),('cl2','A4'),('tr1','C#5'),('tr2','C#5')]:put(p,57,join(seq('C#5:q:acc'),tri('r:e D5:e B4:e'),seq(last+':h:acc')))
put('tr3',57,join(seq('G4:q:acc'),tri('r:e G4:e G4:e'),seq('G4:h:acc')))
for p in ('hn12','hn34'):
 put(p,56,'r:q A4+C#5:q:acc F#4+B4:q:acc A4+E5:q:acc');dynamics(p,56,'f',4)
 put(p,57,join(seq('A4+F#5:q:acc'),tri('r:e A4+G5:e A4+E5:e'),seq('D5+F#5:h:acc')))
for p,o in [('bs1',4),('tb1',4),('tb2',4),('bs2',3),('bt',3),('tu',3),('vc',3),('cb',3)]:
 put(p,56,f'D{o}:q:acc C{o}:q:acc B{o-1}:q:acc A{o-1}:q:acc')
 k=o-1 if p!='cb' else 3;put(p,57,f'G{k}:q:acc F{k}:q:acc Eb{k}:q:acc D{k}:q:acc')
 if p not in ('vc','cb'):dynamics(p,56,'f')
for p,s in [('ob1','r:q Db5:q F5:q Ab5:q'),('ob2','r:q A4:q Db5:q F5:q'),('cl1','r:q G4:q Bb4:q Eb5:q'),('cl2','r:q Eb4:q G4:q Bb4:q'),('bs1','r:q A3:q Db4:q A3:q'),('tb1','r:q F3:q A3:q Db4:q'),('tb2','r:q Db3:q F3:q A3:q')]:put(p,58,s);dynamics(p,58,'mf',4)
for p in ('hn12','hn34'):put(p,58,'r:q Eb4+Ab4:q Ab4+Cb5:q C5+Eb5:q');dynamics(p,58,'mf',4)
for p,n in [('bs2','F2'),('bt','F2'),('tu','F1')]:put(p,58,n+':w');put(p,59,n.replace('F','F#')+':w');dynamics(p,58,'mf')
for p,s in [('ob1','A5:h F#5:h'),('ob2','F#5:h Eb5:h'),('cl1','F5:h D5:h'),('cl2','D5:h B4:h'),('bs1','A3:h Eb4:h'),('hn12','B4+C5:h G4+B4:h'),('hn34','B4+C5:h G4+B4:h'),('tr1','G#5:w'),('tr2','D5:w'),('tr3','B4:w'),('tb1','A3:h F#3:h'),('tb2','Eb3:h C3:h')]:put(p,59,s)
for p in ('fl1','fl2'):put(p,60,'r:h G6:q:acc:ten r:q');dynamics(p,60,'f',8)
put('ob1',60,'G5:q:acc:st r:q G5:q:acc:ten r:q');put('ob2',60,'D5:q:acc:st r:q B4:q:acc:ten r:q')
for p,n in [('cl1','C#5'),('cl2','G4'),('bs1','D4'),('bs2','G2'),('hn12','F#4+A4'),('hn34','D4+A4'),('tr1','A5'),('tr2','C#5'),('tr3','A4'),('tb1','G3'),('tb2','B2'),('bt','G2'),('tu','G1'),('ti','G2'),('vc','G2+D3'),('cb','G2')]:put(p,60,n+':q:acc:st r:q r:h')
for p in ('ob1','ob2','cl1','cl2','bs1','bs2','hn12','hn34','tr1','tr2','tr3','tb1','tb2','bt','tu','ti','vc','cb'):dynamics(p,60,'f')
for m in (58,59):put('ti',m,'C3:w');data['ti'][m][1][0]['trill']=True
dynamics('ti',58,'mp')
put('vo2',54,join(seq('F#4:h.'),tri('Eb4:e Eb4:e Eb4:e')));lyrics('vo2',54,['の','た','い','く']);put('vo2',55,'C5:w');lyrics('vo2',55,['つ'])
put('vo1',56,join(tri('F#4:q F#4:e:ts'),seq('F#4:q:te'),tri('F#4:q F#4:e:ts'),seq('F#4:q:te')));lyrics('vo1',56,['San','te!','','San','te!',''])
put('vo2',57,join(tri('C5:q B4:e:ts'),seq('B4:q:te'),tri('C5:q B4:e:ts'),seq('B4:q:te')));lyrics('vo2',57,['San','te!','','San','te!',''])
for p in ('vo1','vo2'):put(p,58,join(tri('Ab4:e Ab4:e Bbb4:e'),seq('Ab4:h.')));lyrics(p,58,['か','け','よ','う'])
put('v1',54,'r:h C6:h');put('v1',55,'D6:h Eb6:h');put('v1',56,'r:h B5:h')
put('v1',57,join(seq('F6:h Eb6:q:ts'),sext('Eb6:e:te D6:s:ss C6:s B5:s A5:s:se')))
for p,n in [('v1','F5'),('v2','Eb5'),('va','Db4+Ab4'),('vc','F2+F3'),('cb','F2')]:put(p,58,n+':w:tr');dynamics(p,58,'mf')
for p,n in [('v1','F#5'),('v2','D5'),('va','A3+Eb4'),('vc','F#2+Eb3'),('cb','F#2')]:put(p,59,n+':w:tr')
words('v2',58,'unis.');words('va',58,'div.');words('vc',58,'div.')
put('v1',60,'G5:q:acc:st r:q G6:q:acc:ten r:q');put('v2',60,'G4+B4:q:acc:st r:q F5+D6:q:acc:ten r:q');put('va',60,'B3+D4:q:acc:st r:q B4:q:acc:ten r:q')
for p in ('v1','v2','va'):dynamics(p,60,'f')
words('v2',60,'div.');words('va',60,'unis.',8)
for m in (54,55):put('v2',m,join(*[tri('F#4+C5:e:st F#4+C5:e:st F#4+C5:e:st') for _ in range(4)]));put('va',m,join(*[tri('Eb4:e:st Eb4:e:st Eb4:e:st') for _ in range(4)]))
put('v2',56,join(*[tri('A4+D5:e:st A4+D5:e:st A4+D5:e:st') for _ in range(4)]));put('va',56,join(*[tri('F#4:e:st F#4:e:st F#4:e:st') for _ in range(4)]))
for p,n in [('v2','B4+D5'),('va','G4')]:put(p,57,join(*[tri(' '.join([n+':e:st']*3)) for _ in range(3)],seq(n+':q:st')))
for p in ('vc','cb'):put(p,54,'A3:h:ss E3:h:ts');put(p,55,'E3:q:te:se B3:q:ss A3:q E3:q:se')
for p in ('ob1','ob2','cl1','cl2','bs1','bs2','hn12','hn34','tr1','tr2','tr3','tb1','tb2','bt','tu','ti','v1','v2','va','vc','cb'):wedge(p,59,'crescendo');wedge(p,59,'stop',16)
CHECKPOINT=60

# PDF120 / printed119, mm61–75. Two tacet bars precede the second start.
REVIEWED_PAGES[120]=(61,75);SYSTEMS.update({61,70});KEY_CHANGES[63]=0;TEMPOS.update({63:70,70:68});REHEARSALS[63]='A';TIME_CHANGES.update({70:(5,4),71:(4,4),75:(2,4),76:(4,4)})
words('fl1',61,'2nd Start');words('v1',61,'2nd Start')
for p,a,b,c in [('ob1','A4','E5','D#5'),('bs1','A3','E4','D#4')]:
 put(p,63,'r:h '+a+':h');put(p,64,b+':w');put(p,65,'r:h '+a+':h');put(p,66,c+':w');dynamics(p,63,'mp',8)
 for m in (64,66):wedge(p,m,'diminuendo',8);wedge(p,m,'stop',16)
for p,label in [('hn12','2.'),('hn34','3.')]:
 for m in range(63,67):put(p,m,'E4:w'+(':ts' if m%2 else ':te'))
 dynamics(p,63,'p');words(p,63,label)
put('pf',63,'r:q r:e E5:e A4:h:ts');put('pf',64,'A4:w:te');put('pf',65,'r:q r:e D#5:e A4:h:ts');put('pf',66,'A4:w:te');dynamics('pf',63,'mp',6)
for m in (63,65):direction('pf',m,'pedal','start',6);direction('pf',m+2,'pedal','stop')
put('va',67,'r:q F4:q:ss E4:q B3:q:se')
put('va',68,join(seq('C4:e:ss D4:e A3:q:se G#3:e:ss B3:e:se'),tri('A3:e:ss G3:e F3:e:se')));put('va',69,'E3:w')
for p in ('vc','cb'):
 put(p,67,'r:q G3:q:ss F3:q C3:q:se');put(p,68,join(seq('C3:e:ss D3:e A2:q:se G#2:e:ss B2:e:se'),tri('A2:e:ss G2:e F2:e:se')));put(p,69,'E2:w')
for p in ('va','vc','cb'):dynamics(p,67,'mf',4);words(p,67,'misterioso',4);wedge(p,69,'crescendo',4);wedge(p,69,'stop',16)
words('vc',67,'unis.')
TRANSPOSE_CHANGES['fl2',70]=(0,0,0);words('fl2',70,'Flute')
for p,ns,n in [('fl1','F4:s A4:s C#5:s:ts','C#5'),('fl2','A4:s C#5:s F5:s:ts','F5'),('cl1','D#4:s G4:s B4:s:ts','B4')]:
 put(p,70,join(seq('r:h r:q'),tri(ns),seq(n+':q.:te:ts')));put(p,71,n+':h:te r:h');dynamics(p,70,'mp',12);wedge(p,71,'diminuendo');wedge(p,71,'stop',8)
put('pf',71,'r:h r:q A4:q');words('pf',71,'solo',12);dynamics('pf',71,'mp',12)
for m in (72,74):put('pf',m,'A4:q D5:q E5:q F5:e D5:e')
put('pf',73,'E5:q F5:e D5:e E5:q A4:q');put('pf',75,'E5:h')
put('pf',72,'A3:q D3:q E3:q r:q',2);put('pf',73,'A3:e G3:e F3:q E3:h',2);put('pf',74,'D3:w',2)
put('ob1',73,join(seq('r:q E4:q:ss'),tri('C5:q B4:q C5:q')));put('ob1',74,join(seq('E4:q.:se C5:e B4:e:ss C5:e'),tri('E4:e C5:e B4:e')));put('ob1',75,join(tri('C5:e B4:e C5:e'),seq('D5:q:se')));dynamics('ob1',73,'mf',4);wedge('ob1',75,'crescendo',4);wedge('ob1',75,'stop',8)
for p in ('v1','v2'):
 put(p,70,'r:h A6:h.:ts');dynamics(p,70,'p')
 for m in (71,72):put(p,m,'A6:w:te:ts')
put('v1',73,'A6:w:te:ts');put('v1',74,'A6:w:te:ts')
# Violin II changes to G-sharp in m73, ending its earlier A tie in m72.
for e in data['v2'][72][1]:e.pop('tie_start',None)
put('v2',73,'G#6:w:ts');put('v2',74,'G#6:w:te')
put('v1',75,join(seq('A6:q:te'),sext('G#6:s:ss F#6:s E6:s D6:s C6:s B5:s:se')))
put('v2',75,join(seq('G6:q'),sext('G#5:s:ss F#5:s E5:s D5:s C5:s B4:s:se')))
put('va',74,'D#6:w');clef('va',74,'G2');dynamics('va',74,'mp')
put('va',75,join(seq('D6:q'),[{'clef':'C3','dur':0}],sext('E5:s:ss D5:s C5:s B4:s A4:s G#4:s:se')))
for p in ('vc','cb'):put(p,74,'E2:w:ts');put(p,75,'E2:h:te');dynamics(p,74,'mp')
for p in ('v1','v2','va','vc','cb'):wedge(p,74,'crescendo');wedge(p,75,'stop',8)
words('fl1',75,'rit.');words('v1',75,'rit.');words('v2',70,'unis.',8)
for m,s in [(74,'E2:w'),(75,'E2:h')]:put('ti',m,s);data['ti'][m][1][0]['trill']=True
dynamics('ti',74,'mp');wedge('ti',75,'crescendo');wedge('ti',75,'stop',8)
put('cy',75,'u:h:tr:ts');dynamics('cy',75,'mp');wedge('cy',75,'crescendo');wedge('cy',75,'stop',8)
put('hp',75,seq('E3:e')+[{'forward':True,'dur':6}],2);words('hp',75,'gliss. ad lib. ↑↓↑');dynamics('hp',75,'mp');wedge('hp',75,'crescendo');wedge('hp',75,'stop',8);dynamics('hp',75,'f',8)
CHECKPOINT=75

# PDF121 / printed120, mm76–80.
REVIEWED_PAGES[121]=(76,80);SYSTEMS.add(76);TEMPOS[76]=69;REHEARSALS[76]='B'
TRANSPOSE_CHANGES['fl2',76]=(0,0,1);words('fl2',76,'Piccolo')
FL_ARPS={76:['E6 C6 A5','r E5 A5','E6 C6 A5','r E5 C6'],77:['D#6 B5 F#5','r D#5 F#5','D#6 B5 F#5','r D#5 B5'],78:['D6 A5 F5','r D5 F5','D6 A5 F5','r E5 A5'],79:['C6 A5 E5','r C5 E5','C6 A5 E5','r C5 A5']}
FL_ARPS[80]=FL_ARPS[76]
CL_ARPS={76:['F#5 D5 B4','r F#4 B4','F#5 D5 B4','r F#4 D5'],77:['E#5 C#5 G#4','r E#4 G#4','E#5 C#5 G#4','r E#4 C#5'],78:['E5 B4 G4','r E4 G4','E5 B4 G4','r F#4 B4'],79:['D5 B4 F#4','r D4 F#4','D5 B4 F#4','r D4 B4']};CL_ARPS[80]=CL_ARPS[76]
def arp_triplets(groups,slur=True):
 out=[]
 for g in groups:
  ns=g.split();es=tri(' '.join(n+':e' for n in ns))
  if slur:
   sounded=[e for e in es if e['pitch']!='r'];sounded[0]['slur_start']=True;sounded[-1]['slur_stop']=True
  out.extend(es)
 return out
for m in range(76,81):
 for p in ('fl1','fl2','hp'):put(p,m,arp_triplets(FL_ARPS[m]))
 for p in ('cl1','cl2'):put(p,m,arp_triplets(CL_ARPS[m]))
 gs=[[re.sub(r'(\d)$',lambda q:str(int(q[1])-1),n) if n!='r' else n for n in g.split()] for g in FL_ARPS[m]]
 put('xy',m,arp_triplets([' '.join(g) for g in gs],False))
for p in ('fl1','fl2','cl1','cl2','hp','xy'):dynamics(p,76,'f')
for p,a,b,c,d,e,f,g,h in [('ob1','A4','E5','D#5','B4','D5','F5','E5','D5'),('ob2','E4','C5','B4','F#4','A4','D5','C5','B4'),('tr1','B4','F#5','E#5','C#5','E5','G5','F#5','E5'),('tr2','F#4','D5','D5','G#4','B4','E5','D5','C#5'),('tr3','D4','B4','G#4','E#4','G4','B4','A4','G4'),('tb1','A3','E4','D#4','B3','A3','D4','C4','B3'),('tb2','E3','C4','B3','F#3','F3','A3','G3','F3')]:
 put(p,76,f'r:q {a}:q {b}:h');put(p,77,f'{c}:q {d}:h.');put(p,78,join(seq(f'r:q {e}:q {f}:q'),tri(f'{f}:e {g}:e {h}:e')));dynamics(p,76,'f',4)
for p in ('hn12','hn34'):
 put(p,76,'r:q B3+E4:q G4+B4:h');put(p,77,'F#4+A4:q C#4+F#4:h.');put(p,78,join(seq('r:q E4+A4:q A4+C5:q'),tri('C5+E5:e B4+D5:e A4+C5:e')))
 put(p,79,'G4+B4:q E4+G4:h.');put(p,80,'r:q E4+G4:q G4+E5:h');dynamics(p,76,'f',4)
for p,n in [('ob1','E5'),('ob2','D5'),('tr1','F#5'),('tr2','D5'),('tr3','B4')]:put(p,79,n+':w')
for p,a,b in [('ob1','C5','A5'),('ob2','A4','E5'),('tr1','D5','B5'),('tr2','B4','F#5'),('tr3','F#4','D5')]:put(p,80,f'r:q {a}:q {b}:h')
for p,n in [('bs1','C3'),('bs2','A2'),('bt','A2'),('tu','A1'),('vc','A2'),('cb','A2')]:
 for m in (76,77,78):put(p,m,('F#3' if m==77 else 'F3' if m==78 else n) +':w'+(':tr' if p=='vc' else '') if p=='bs1' else n+':w'+(':tr' if p=='vc' else ''))
 dynamics(p,76,'f')
for p,o,a in [('bs1',2,'E3'),('bs2',2,'A2'),('bt',2,'A2'),('tu',1,'A1'),('vc',2,'A2'),('cb',2,'A2')]:
 put(p,79,join(seq(f'{a}:q'+(':tr' if p=='vc' else '')+f' E{o}:q:ten'),tri(f'C{o+1}:e:acc B{o}:e:acc A{o}:e:acc'),tri(f'B{o}:e:acc C{o+1}:e:acc A{o}:e:acc')))
 last='E3' if p=='bs1' else f'A{o}'
 put(p,80,join(tri(f'E{o+1}:e:acc D{o+1}:e:acc C{o+1}:e:acc'),seq(last+':h.:acc'+(':tr' if p=='vc' else ''))))
put('tb1',79,join(seq('C4:q E3:q:ten'),tri('C4:e:acc B3:e:acc A3:e:acc'),tri('B3:e:acc C4:e:acc A3:e:acc')))
put('tb2',79,join(seq('E3:q E3:q:ten'),tri('D4:e:acc C4:e:acc B3:e:acc'),tri('C4:e:acc D4:e:acc B3:e:acc')))
for p,last in [('tb1','B3'),('tb2','E3')]:put(p,80,join(tri('E4:e:acc D4:e:acc C4:e:acc'),seq(last+':h.:acc')))
put('ti',76,'A2:q r:q r:h');put('ti',77,join(seq('r:q E2:q:acc A2:e:acc E2:e:acc'),tri('A2:e:acc E2:e:acc A2:e:acc')));put('ti',78,'A2:q:acc r:q r:h');put('ti',79,'r:q E2:q:acc C3:q:acc C3:q:acc');put('ti',80,join(tri('E3:e:acc E3:e:acc C3:e:acc'),seq('A2:q:acc r:h')));dynamics('ti',76,'f')
put('bd',76,'u:q r:q r:h');words('bd',76,'Crash Cymbals');dynamics('bd',76,'f');PERCUSSION_MIDI_CHANGES['bd',76]=49
put('cy',76,'u:q:te r:q r:h');dynamics('cy',76,'f');put('cy',79,'r:h u:h:ts');put('cy',80,'u:q:te r:q r:h')
for m,s in [(76,'A4:h E4:q A4:q'),(77,'B4:h F#4:q B4:q'),(78,'D5:h A4:q D5:q'),(79,'C5:h A4:q E4:q'),(80,'A4:h E4:q A4:q')]:put('bells',m,s)
dynamics('bells',76,'f');words('bells',76,'Tubular Bells');words('xy',76,'Glockenspiel')
# Piano dotted-eighth-plus-32nd figures: preserve both dots and exact onset.
def ddouble(p):
 e=seq(p+':e')[0];e.update(dur=Fraction(7,2),dot=True,dots=2);return [e]
put('pf',76,join(seq('E3+A3+C4+E4:q'),ddouble('A3+C4+E4+A4'),seq('A4+C5+E5+A5:t A4+C5+E5+A5:q E4+A4+C5+E5:q')))
put('pf',77,join(seq('F#4+B4+D#5+F#5:q B4+D#5+F#5+B5:h'),tri('A4+A5:e:acc B4+B5:e:acc C5+C6:e:acc')))
put('pf',78,join(seq('D5+F5+A5+D6:q'),ddouble('F4+A4+D5'),seq('D5+F5+A5+D6:t D5+F5+A5+D6:q'),tri('D5+D6:e:acc C5+C6:e:acc B4+B5:e:acc')))
put('pf',79,join(seq('C5+C6:q:acc E4+E5:q:ten'),tri('C6+C7:e:acc B5+B6:e:acc A5+A6:e:acc'),tri('B5+B6:e:acc C6+C7:e:acc A5+A6:e:acc')))
direction('pf',79,'octave-shift','down',8)
put('pf',80,join(tri('E6+E7:e:acc D6+D7:e:acc C6+C7:e:acc'),seq('D6+D7:q:acc:ts'),tri('D6+D7:q:te A5+A6:e'),tri('F5+F6:e E5+E6:e D5+D6:e')))
direction('pf',80,'octave-shift','stop',Fraction(32,3));putv('pf',80,3,'r:q A3+C4+E4+A4:h.')
for m in (76,77,78):put('pf',m,'A1+A2:h. A1+A2:q',2)
put('pf',79,join(seq('A1+A2:q E1+E2:q:ten'),tri('C2+C3:e:acc B1+B2:e:acc A1+A2:e:acc'),tri('r:e C2+C3:e:acc A1+A2:e:acc')),2)
put('pf',80,join(tri('E2+E3:e:acc D2+D3:e:acc C2+C3:e:acc'),seq('A1+A2:h:acc A1+A2:q')),2);dynamics('pf',76,'f');words('pf',76,'tutti')
for m in (76,77,78):put('v1',m,'A5:w'+(':ts' if m==76 else ':ts:te'));data['v1'][m][1][0]['trill']=True
put('v1',79,join(seq('A5:h.:te'),sept('E5:s:ss F5:s G5:s A5:s B5:s C6:s D6:s:se')));data['v1'][79][1][0]['trill']=True
put('v1',80,'E6:w');data['v1'][80][1][0]['trill']=True
for m,n in [(76,'C5+E5'),(77,'B4+D#5'),(78,'D5+F5'),(79,'C5+E5'),(80,'C5+A5')]:put('v2',m,n+':w:tr')
VA_ARPS={76:['E4 C4 A3','E3 A3 C4','E4 C4 A3','E3 A3 C4'],77:['F#4 D#4 B3','F#3 B3 D#4','F#4 D#4 B3','F#3 B3 D#4'],78:['A4 F4 D4','A3 D4 F4','A4 F4 D4','A3 D4 F4']}
for m,g in VA_ARPS.items():put('va',m,arp_triplets(g))
put('va',79,join(tri('A4:e:ss E4:e C4:e:se'),seq('E3:q:ten'),tri('E4:e:acc D4:e:acc C4:e:acc'),tri('D4:e:acc E4:e:acc C4:e:acc')))
put('va',80,join(tri('E4:e:acc D4:e:acc C4:e:acc'),seq('A3:q:ten'),tri('A4:e:ss E4:e C4:e:se'),tri('A3:e:ss C4:e E4:e:se')))
for p in ('v1','v2','va'):dynamics(p,76,'f')
words('v2',76,'div.')
for p in ('v1','v2'):
 for m,t in [(76,'diminuendo'),(77,'crescendo'),(78,'diminuendo'),(79,'crescendo'),(80,'diminuendo')]:wedge(p,m,t,4 if m==76 else 0);wedge(p,m,'stop',16)
for p in ('fl1','v1'):words(p,79,'rit.');words(p,80,'a tempo')
CHECKPOINT=80

# PDF122 / printed121, mm81–85.
REVIEWED_PAGES[122]=(81,85);SYSTEMS.add(81);TIME_CHANGES[82]=(3,4);TEMPOS[82]=80
for p in ('fl1','fl2','hp'):put(p,81,arp_triplets(['F#6 B5 F#5','r F#5 B5','F#6 B5 F#5','r F#5 B5']))
for p in ('cl1','cl2'):put(p,81,arp_triplets(['G#5 C#5 G#4','r G#4 C#5','G#5 C#5 G#4','r G#4 C#5']))
put('xy',81,arp_triplets(['F#5 B4 F#4','r F#4 B4','F#5 B4 F#4','r F#4 B4'],False))
for p,a,b in [('ob1','B5','F#5'),('ob2','F#5','D#5'),('bs1','F#3','B3'),('hn12','A#4+F#5','A#4+C#5'),('hn34','A#4+F#5','A#4+C#5'),('tr1','C#6','G#5'),('tr2','G#5','E#5'),('tr3','E#5','D5'),('tb1','F#4','D4'),('tb2','C4','G#3')]:put(p,81,f'{a}:q {b}:h.')
for p,n in [('bs2','A2'),('bt','A2'),('tu','A1'),('vc','A2'),('cb','A2')]:put(p,81,n+':w'+(':tr' if p=='vc' else ''))
put('ti',81,join(seq('r:q E2:q:acc A2:e:acc E2:e:acc'),tri('A2:e:acc E2:e:acc A2:e:acc')))
put('bells',81,'B4:h F#4:q B4:q')
put('pf',81,'B3+D#4+F#4+B4:q:ten B4+D#5+F#5+B5:h.')
putv('pf',81,3,join(seq('r:h'),quint('B3:s:ss D#4:s F#4:s B4:s D#5:s'),sext('B4:s D#5:s F#5:s B5:s D#6:s F#6:s')))
put('pf',81,'B1+B2:q B3+D#4+F#4:h.',2)
put('pf',82,'B6:q:se r:q r:q');direction('pf',82,'octave-shift','down');direction('pf',82,'octave-shift','stop',4)
for m in (83,84,85):
 put('pf',m,join(*[sext('B5:s:ss F5:s C#5:s A4:s G4:s D#4:s:se') for _ in range(3)]))
dynamics('pf',83,'mp');words('pf',83,'misterioso')
put('v1',81,'D#6:w');data['v1'][81][1][0]['trill']=True
put('v2',81,'C5+B5:w:tr')
put('va',81,arp_triplets(['A4 D#4 B3','A3 B3 D#4','A4 D#4 B3','A3 B3 D#4']))
for p in ('ob1','ob2','bs1','bs2','hn12','hn34','tr1','tr2','tr3','tb1','tb2','bt','tu'):wedge(p,81,'diminuendo',4);wedge(p,81,'stop',6);wedge(p,81,'crescendo',6);wedge(p,81,'stop',16)
for p in ('v1','v2','va','vc','cb'):wedge(p,81,'crescendo',0 if p not in ('vc','cb') else 8);wedge(p,81,'stop',16)
for p,n in [('v2','F#5'),('va','G4')]:
 put(p,82,n+':h.:ts');put(p,83,n+':h.:te');dynamics(p,82,'mf');wedge(p,82,'crescendo',8);wedge(p,83,'stop',12)
words('v2',82,'unis.')
for p in ('v1','v2'):put(p,85,'G6:h.:ts');dynamics(p,85,'p')
put('vc',83,'r:q r:q D#3:q');dynamics('vc',83,'mf',8);words('vc',83,'misterioso',8)
put('vc',84,join(seq('C#4:q'),tri('B3:e:ss G3:e A3:e:se'),seq('F3:e:ss G3:e:se')))
put('vc',85,join(seq('B2:q.:ss C#3:e:se'),tri('B2:e:ss A2:e G2:e:se')))
CHECKPOINT=85

# PDF123 / printed122, mm86–92.
REVIEWED_PAGES[123]=(86,92);SYSTEMS.add(86);TEMPOS.update({87:73,91:146});TIME_CHANGES[91]=(4,4)
for p in ('v1','v2'):put(p,86,'G6:h.:te')
put('vc',86,'F2:h.')
put('pf',86,join(*[sext('B5:s:ss F5:s C#5:s A4:s G4:s D#4:s:se') for _ in range(3)]));put('pf',87,'B5:h.')
put('hp',86,seq('F3:e')+[{'forward':True,'dur':10}],2);data['hp'][86][2][0]['gliss_start']=True
put('hp',87,'B6:h.');data['hp'][87][1][0]['gliss_stop']=True
words('hp',86,'上行形のみ、ゆっくりめのgliss.で');words('hp',86,'gliss. ad lib.',4,2);dynamics('hp',86,'p',0,2);wedge('hp',86,'crescendo',4,2);wedge('hp',86,'stop',12,2);dynamics('hp',87,'mf')
put('ti',87,'E2:h.');data['ti'][87][1][0]['trill']=True;put('ti',88,'E2:q r:q r:q');dynamics('ti',87,'mp');wedge('ti',87,'crescendo');wedge('ti',87,'stop',12);dynamics('ti',88,'f')
put('cy',87,'u:h.:tr:ts');put('cy',88,'u:q:te r:q r:q');dynamics('cy',87,'mp');wedge('cy',87,'crescendo');wedge('cy',87,'stop',12);dynamics('cy',88,'f')
put('xy',88,'u:h.');clef('xy',88,'percussion');TRANSPOSE_CHANGES['xy',88]=(0,0,0);PERCUSSION_MIDI_CHANGES['xy',88]=52;words('xy',88,'Tam-tam');dynamics('xy',88,'f')
for p in ('cl1','cl2'):
 for m in (88,89,90):put(p,m,'C4:e'+(':ss' if m in (88,89) else '')+' G#4:e D4:e A#4:e E4:e '+('C5:e:se' if m==90 else 'F#4:e'+(':se' if m==88 else '')))
 wedge(p,88,'crescendo');wedge(p,88,'stop',12);dynamics(p,89,'mf');wedge(p,89,'crescendo',2);wedge(p,90,'stop',12)
for m in (88,89,90):put('hp',m,'Bb3:e'+(':ss' if m in (88,89) else '')+' Gb4:e C4:e Ab4:e D4:e '+('Bb4:e:se' if m==90 else 'E4:e'+(':se' if m==88 else '')))
dynamics('hp',88,'f')
for p,a,b,c,d,e,f,last in [
 ('bs1','G#3','F#3','A#3','C4','D4','A#3','C4'),('bs2','G#3','F#3','A#3','C4','D4','A#3','E3'),
 ('hn12','G4+B4','F4+A4','A4+C#5','B4+D#5','C#5+F#5','A4+C#5','B4+D#5'),
 ('hn34','G4+B4','F4+A4','A4+C#5','B4+D#5','C#5+F#5','A4+C#5','B4+D#5'),
 ('tr1','A#4','G#4','C5','D5','E5','C5','D5'),('tr2','A#4','G#4','C5','D5','E5','C5','D5'),('tr3','A#4','G#4','C5','D5','E5','C5','D5'),
 ('tb1','C4','A#3','D4','E4','F#4','D4','E4'),('tb2','G#3','F#3','A#3','C4','D4','A#3','C4'),
 ('bt','E3','D3','F#3','G#3','A#3','F#3','G#3')]:
 put(p,88,f'{a}:q {b}:q {c}:q');put(p,89,f'{d}:q {e}:e {f}:e {d}:q:ts');put(p,90,f'{d}:q:te {e}:e {f}:e {last}:q')
 if p not in ('bs1','bs2'):dynamics(p,88,'f')
for p,n in [('tu','E2'),('va','E3'),('vc','E2'),('cb','E2')]:
 for m in (88,89,90):
  put(p,m,n+':h.'+(':ts' if m==88 else ':te:ts' if m==89 else ':te')+(':tr' if p=='vc' else ''))
  if p=='va':data[p][m][1][0]['trill']=True
 dynamics(p,88,'f')
for p in ('v1','v2'):
 for m in (88,89):put(p,m,arp_triplets(['G#6 E6 C6','G#5 C6 E6','G#6 E6 C6']))
 put(p,90,join(arp_triplets(['G#6 E6 C6','E5 G#5 C6']),tri('D6:e:ten F#6:e:ten Bb6:e:ten')));dynamics(p,88,'f')
put('pf',88,'r:q E5+G#5+C6:q:acc Bb4+D5+F#5:q:acc');put('pf',89,'C5+E5+G#5:q:acc F#4+Bb4+D5:q:acc D5+F#5+Bb5:q:acc');put('pf',90,'C5+E5+G#5:q:acc G5+C6+F#6:h:acc');dynamics('pf',88,'f')
for m in (88,89,90):put('pf',m,'E1+E2:h.'+(':ts' if m==88 else ':te:ts' if m==89 else ':te'),2)
for p,n in [('tr1','G#5'),('tr2','E5'),('tr3','C5'),('tb1','C4'),('tb2','G#3'),('bt','E3'),('ti','E2')]:
 put(p,91,n+':w');dynamics(p,91,'sfzp');wedge(p,91,'crescendo',8);wedge(p,91,'stop',16)
 if p=='ti':data[p][91][1][0]['trill']=True
for p in ('fl1','fl2','ob1','ob2','v1','v2'):
 first='B4:s:ss A4:s G#4:s F#4:s E4:s D4:s:se' if p=='v2' else 'B5:s:ss A5:s G#5:s F#5:s E5:s D5:s:se'
 second='G#5:s:ss F#5:s E5:s D5:s C5:s B4:s:se' if p=='v2' else 'G5:s:ss F#5:s E5:s D5:s C5:s B4:s:se' if p in ('ob1','ob2') else 'G#6:s:ss F#6:s E6:s D6:s C6:s B5:s:se'
 put(p,92,join(seq('r:q'),sext(first),seq('r:q'),sext(second)));dynamics(p,92,'f',4)
for p,n in [('cl1','E4'),('cl2','B3'),('bs1','E3'),('bs2','E2'),('hn12','F#4+B4'),('hn34','E4+A4'),('tb1','A3'),('tb2','D3'),('bt','E2'),('tu','E2'),('ti','E2'),('bd','u'),('va','D3+B3'),('vc','E2+A2'),('cb','E2')]:
 put(p,92,f'{n}:q:acc:st r:q {n}:q:acc:st r:q');dynamics(p,92,'f')
for p in ('va','vc'):words(p,92,'div.')
words('bd',92,'B.D.');PERCUSSION_MIDI_CHANGES['bd',92]=36
put('cy',92,'r:h u:h:tr:ts');dynamics('cy',92,'mp',8);wedge('cy',92,'crescendo',8);wedge('cy',92,'stop',16)
CHECKPOINT=92

# PDF124 / printed123, mm93–99.
REVIEWED_PAGES[124]=(93,99);SYSTEMS.add(93);REHEARSALS[93]='C';TIME_CHANGES.update({93:(3,4),99:(4,4),100:(3,4)})
for p in ('fl1','fl2'):
 for m in range(93,98):put(p,m,join(tri('A5:s:ss E5:s A4:s:se'),seq('r:e r:q'),tri('A5:s:ss E5:s A4:s:se'),seq('r:e')))
 dynamics(p,93,'mf')
for p,n in [('ob1','A4'),('ob2','A4'),('cl1','D4'),('cl2','B3'),('bs1','E3'),('bs2','A2'),('tr1','B5'),('tr2','D5'),('tr3','B4'),('tb1','A3'),('tb2','C3'),('bt','A2'),('tu','A1')]:put(p,93,f'{n}:q:acc:st r:q r:q')
for p,n in [('hn12','G4+E5'),('hn34','E4+B4')]:
 put(p,93,f'{n}:q:acc:st E4:q E5:q');put(p,94,'D#5:q E4:q r:q');put(p,95,'D5:q E4:q D5:q');put(p,96,'C5:q E4:q r:q');put(p,97,'B4:q A#4:q B4:q');dynamics(p,93,'mf',4)
words('hn12',93,'a2',4);words('hn34',93,'3.',4)
for p,o in [('bs1',2),('bs2',2),('bt',2),('tu',1),('vc',2),('cb',2)]:
 put(p,98,f'E{o+1}:q:acc B{o}:q:acc G#{o}:q:acc');put(p,99,f'F{o}:h.'+(':tr' if p in ('vc','cb') else '')+' r:q');dynamics(p,98,'mf');dynamics(p,99,'fp');wedge(p,99,'crescendo',4);wedge(p,99,'stop',12)
for p,n in [('tr1','E5'),('tr2','D5'),('tr3','Bb4')]:put(p,99,n+':h. r:q');dynamics(p,99,'fp');wedge(p,99,'crescendo',4);wedge(p,99,'stop',12);dynamics(p,99,'f',12)
for m in range(93,98):
 put('ti',m,'A2:q r:e E2:e A2:q' if m%2 else 'A2:q r:q A2:q');put('bd',m,'u:q r:q u:q');put('bells',m,'u:s u:s u:s u:s u:e u:e u:e u:e')
for p in ('ti','bd','bells'):dynamics(p,93,'mf')
clef('bells',93,'percussion');TRANSPOSE_CHANGES['bells',93]=(0,0,0);PERCUSSION_MIDI_CHANGES['bells',93]=38;words('bells',93,'Snare Drum')
put('bells',99,'u:h.:tr r:q');dynamics('bells',99,'fp');wedge('bells',99,'crescendo',4);wedge('bells',99,'stop',12);dynamics('bells',99,'f',12)
put('cy',93,'u:q:te r:q r:q');dynamics('cy',93,'f');put('xy',93,'u:h.');dynamics('xy',93,'mf');data['xy'][93][1].append({'clef':'G2','dur':0})
put('hp',99,seq('r:h r:q F3:e')+[{'forward':True,'dur':2}],2);data['hp'][99][2][2]['gliss_start']=True;words('hp',99,'gliss.',12,2);dynamics('hp',99,'mp',12,2);wedge('hp',99,'crescendo',12,2);wedge('hp',99,'stop',16,2);dynamics('hp',99,'f',16,2)
for m,s,ls in [(93,'r:q A4:q G#4:q',['そ','の']),(94,'E4:q E4:q F4:q',['ひ','と','み']),(95,'E4:q r:q C4:q',['に','わ']),(96,'F4:q G4:q. F4:e',['たし','の','す']),(97,'E4:e D#4:e E4:h',['が','た','を'])]:put('vo1',m,s);lyrics('vo1',m,ls)
put('v1',93,'A5:e:acc:st A4:s A4:s A4:e A4:e A4:e A4:e');put('v2',93,'A4:e:acc:st E4:s E4:s E4:e E4:e E4:e E4:e');put('va',93,'A3:e:acc:st C4:s C4:s C4:e C4:e C4:e C4:e')
for p in ('v1','v2','va','vc','cb'):words(p,93,'stacc.',2 if p not in ('vc','cb') else 0)
for p in ('va','vc'):words(p,93,'unis.')
for p,ns in [('v1',['G#4','G4','F4','E4']),('v2',['E4','E4','D4','C4']),('va',['C4','C4','A3','A3'])]:
 for m,n in enumerate(ns,94):
  ending=f'{n}:e {n}:e {n}:e {n}:e'
  if m==97:ending='D#4:e D#4:e E4:e C4:e' if p=='v1' else 'C4:e C4:e C4:e A3:e' if p=='v2' else 'A3:e A3:e A3:e E3:e'
  put(p,m,' '.join([n+':s']*4)+' '+ending)
for p in ('vc','cb'):
 for m,ns in [(93,'A2 E2 A2 E3'),(94,'A2 D#3 A2 E3'),(95,'A2 E2 A2 E3'),(96,'A2 D3 A2 D3'),(97,'A2 E2 A2 C3')]:put(p,m,'A2:s A2:s A2:s A2:s '+' '.join(n+':e' for n in ns.split()))
for p,n in [('v1','D4'),('v2','B3'),('va','G#3')]:put(p,98,n+':h.');dynamics(p,98,'mp');wedge(p,98,'crescendo',4);wedge(p,98,'stop',12)
for p,n in [('v1','F4'),('v2','B3')]:
 put(p,99,join(seq(n+':h.:tr'),sept('B4:s:ss A4:s G#4:s F#4:s E4:s D4:s C4:s:se')));dynamics(p,99,'fp');wedge(p,99,'crescendo',4);wedge(p,99,'stop',12);wedge(p,99,'diminuendo',12);wedge(p,99,'stop',16)
put('va',99,'F3+Ab3:h.:tr r:q');words('va',99,'div.');dynamics('va',99,'fp');wedge('va',99,'crescendo',4);wedge('va',99,'stop',12)
CHECKPOINT=99

# PDF125 / printed124, mm100–106.
REVIEWED_PAGES[125]=(100,106);SYSTEMS.add(100)
def four_six(n):return ' '.join([n+':s']*4)
for p,ns in [('fl1',['B5','C6','A5','G#5','G#5','A5','A#5']),('fl2',['E5']*7),('ob1',['E5']*7),('ob2',['B4','C5','A4','G#4','G#4','A4','A#4']),('cl1',['C#5','D5','B4','A#4','A#4','B4','B#4']),('cl2',['F#4']*7)]:
 for m,n in enumerate(ns,100):put(p,m,four_six(n)+' '+(f'{n}:e {n}:e r:e {n}:e' if m==103 else f'{n}:q r:q'))
 dynamics(p,100,'mf');words(p,100,'stacc.');words(p,104,'poco a poco cresc.')
for p,ns in [('tr1',['A#4','B4','B4','C#5','C#5','D5','D#5']),('tr2',['A#4','B4','B4','A#4','A#4','B4','B#4']),('tr3',['F#4']*7)]:
 for m,n in enumerate(ns,100):put(p,m,'r:q '+four_six(n)+' '+(f'{n}:e {n}:e' if m==103 else f'{n}:q'))
 dynamics(p,100,'mf',4);words(p,100,'stacc.',4);words(p,104,'poco a poco cresc.',4)
for m,n in enumerate(['G3','A3','A3','G#3','G#3','A3','A#3'],100):put('tb1',m,n+':h.');put('tb2',m,'E3:h.')
for p in ('tb1','tb2'):dynamics(p,100,'mf');words(p,104,'poco a poco cresc.')
for m in range(100,107):
 put('ti',m,'E2:q r:q '+(four_six('E2') if m in (101,103,105) else 'E2:q'));put('bd',m,'u:q r:q u:q');put('bells',m,'u:s u:s u:s u:s u:e u:e u:e u:e')
 put('xy',m,four_six('E4')+' '+('E4:e E4:e r:e E4:e' if m==103 else 'E4:e r:e r:q'))
for p in ('ti','bd','bells','xy'):dynamics(p,100,'mf');words(p,104,'poco a poco cresc.')
words('xy',100,'Xylophone');TRANSPOSE_CHANGES['xy',100]=(0,0,1)
# The harp glissando at 99 has no fixed terminal pitch in the source.
data['hp'][99][2][2].pop('gliss_start',None)
for p,m,s,ls in [('vo2',100,'E4:q E4:q F4:q',['そ','の','み']),('vo2',101,'E4:q C4:q D4:q',['み','に','わ']),('vo2',102,'E4:q E4:q F4:q',['たし','の','こ']),('vo2',103,'E4:q G#4:h',['え','を']),('vo1',104,'E4:q E4:q F4:q',['そ','の','む']),('vo1',105,'E4:q C4:q D4:q',['ね','に','わ']),('vo1',106,'E4:q F4:q E4:q',['たし','が','く'])]:put(p,m,s);lyrics(p,m,ls)
for p in ('v1','v2'):
 for m,s in [(100,'B3:h.'),(101,'C4:h D4:s:ss E4:s F4:s E4:s:se'),(102,'D4:h:ts D4:e:te D4:s:ss C4:s:se'),(103,'B3:h C4:s:ss D4:s E4:s F#4:s:se'),(104,'G#4:h:ts G#4:e:te F#4:s:ss G#4:s:se'),(105,'A4:h.'),(106,'A#4:h:ts A#4:e:te G##4:s:ss A#4:s:se')]:put(p,m,s)
 dynamics(p,100,'mf');words(p,104,'poco a poco cresc.')
for m in range(100,107):
 n='E3' if m<104 else 'E3+'+{104:'G#3',105:'A3',106:'A#3'}[m];put('va',m,four_six(n)+' '+' '.join([n+':e']*4))
 n='E2+'+{100:'B2',101:'A2',102:'C3',103:'B2',104:'B2',105:'B2',106:'B2'}[m]
 put('vc',m,four_six(n)+' '+(f'{n}:e {n}:e {n}:s {n}:s {n}:e' if m in (101,103,105) else ' '.join([n+':e']*4)))
 put('cb',m,four_six('E2')+' E2:e E2:e E2:e E2:e')
for p in ('va','vc','cb'):words(p,100,'stacc.');words(p,104,'poco a poco cresc.')
words('va',100,'unis.');words('va',104,'div.');words('vc',100,'div.')
CHECKPOINT=106

# PDF126 / printed125, mm107–112.
REVIEWED_PAGES[126]=(107,112);SYSTEMS.add(107);TIME_CHANGES[112]=(5,8);TEMPOS[112]=98
for p,ns in [('fl1',['B5','B5','B5','C6','C6']),('fl2',['E5']*5),('ob1',['E5','G#5','G#5','A5','A#5']),('ob2',['B4','E5','E5','E5','E5']),('cl1',['C#5','C#5','C#5','B4','A#4']),('cl2',['F#4']*5)]:
 for m,n in enumerate(ns,107):put(p,m,four_six(n)+' '+(f'{n}:e {n}:e r:e {n}:e' if m in (107,111) else f'{n}:q r:q'))
for p,ns in [('tr1',['C#5','F#5','F#5','F#5','F#5']),('tr2',['A#4','C#5','B4','B4','A#4']),('tr3',['F#4']*5)]:
 for m,n in enumerate(ns,107):put(p,m,'r:q '+four_six(n)+' '+(f'{n}:e {n}:e' if m in (107,111) else f'{n}:q'))
 dynamics(p,108,'f',4)
for p in ('hn12','hn34'):
 put(p,107,'B4:h.');put(p,108,'F#5:h.');put(p,109,'B4:h.');put(p,110,join(seq('E5:h'),tri('r:e F#5:e:ss E5:e:se')));put(p,111,'D#5:h.');words(p,107,'a2');wedge(p,107,'crescendo');wedge(p,107,'stop',12);dynamics(p,108,'f');wedge(p,111,'crescendo',4);wedge(p,111,'stop',12)
for p,ns in [('tb1',['B3','E4','D4','C4','B3']),('tb2',['G#3','G#3','A3','A3','G#3'])]:
 for m,n in enumerate(ns,107):put(p,m,n+':h.')
 dynamics(p,108,'f');wedge(p,111,'crescendo',4);wedge(p,111,'stop',12)
for m in range(108,112):put('bt',m,'E3:h.')
dynamics('bt',108,'f');wedge('bt',111,'crescendo',4);wedge('bt',111,'stop',12)
for m in range(107,112):
 put('ti',m,'E2:q r:q '+(four_six('E2') if m in (107,109,111) else 'E2:q'));put('bd',m,'u:q r:q u:q');put('bells',m,'u:s u:s u:s u:s u:e u:e u:e u:e');put('xy',m,four_six('E4')+' '+('E4:e E4:e r:e E4:e' if m in (107,111) else 'E4:e r:e r:q'))
for p in ('ti','bd','bells','xy'):dynamics(p,108,'f')
for p,m,s,ls in [('vo1',107,'G#4:q E4:h',['い','を']),('vo1',108,'E4:q G#4:q A4:q',['ぶ','た','い']),('vo1',109,'G#4:q E4:q F4:q',['じょ','う','に']),('vo1',110,'A4:q G#4:q A4:q',['は','ひ','ば']),('vo1',111,'A4:q B4:h',['な','を']),('vo2',108,'E4:q E4:q F4:q',['ぶ','た','い']),('vo2',109,'E4:q C4:q D4:q',['じょ','う','に']),('vo2',110,'E4:q E4:q F4:q',['は','ひ','ば']),('vo2',111,'E4:q G#4:h',['な','を'])]:put(p,m,s);lyrics(p,m,ls)
for p,o in [('v1',6),('v2',5)]:
 put(p,107,'B4:h.');put(p,108,f'B{o-1}:h E{o}:q:ts');put(p,109,f'E{o}:q:te F{o}:q:ss E{o}:q:se');put(p,110,join(seq(f'E{o}:h:ts'),tri(f'E{o}:e:te D{o}:e:ss C{o}:e:se')));put(p,111,f'B{o-1}:h.');wedge(p,107,'crescendo');wedge(p,107,'stop',12);dynamics(p,108,'f')
for m,n in [(107,'G#3+B3'),(108,'B3+E4'),(109,'A3+D4'),(110,'A3+C4'),(111,'G#3+B3')]:
 put('va',m,four_six(n)+' '+' '.join([n+':e']*4) if m==107 else f'{n}:s {n}:s {n}:e {n}:e {n}:e {n}:s {n}:s {n}:e')
 n='E2+B2' if m==107 else 'E2+C3';put('vc',m,four_six(n)+' '+(f'{n}:e {n}:e {n}:s {n}:s {n}:e' if m in (107,109,111) else ' '.join([n+':e']*4)))
 put('cb',m,four_six('E2')+' E2:e E2:e E2:e E2:e')
for p in ('va','vc','cb'):dynamics(p,108,'f')
for p,n in [('fl1','B5'),('fl2','E5'),('ob1','G#5'),('ob2','D5'),('cl1','C#5'),('cl2','A#4'),('hn12','F#4+B4'),('hn34','F#4+B4'),('tr1','F#5'),('tr2','C#5'),('tr3','A#4'),('tb1','C4'),('tb2','E3'),('bt','G#2'),('tu','G#1'),('ti','G#2'),('va','G#3+D4'),('vc','G#2+E3'),('cb','G#2')]:put(p,112,f'{n}:q:acc:st r:q r:e')
put('bells',112,'u:q.:tr u:q:tr');put('cy',112,'u:q.:tr:ts u:q:tr:te:ts')
for p in ('bells','cy'):dynamics(p,112,'mp');wedge(p,112,'crescendo',2);wedge(p,112,'stop',10)
put('xy',112,'E4:e r:e r:q r:e');put('hp',112,seq('r:q E3:e')+[{'forward':True,'dur':4}],2);words('hp',112,'gliss.',4,2);dynamics('hp',112,'mp',4,2);wedge('hp',112,'crescendo',4,2);wedge('hp',112,'stop',10,2)
put('v1',112,'G#5:h:tr:ts G#5:e:tr:te');put('v2',112,join(seq('E5:q.:tr:acc'),tri('F#5:s E5:s D5:s'),tri('C5:s B4:s A4:s')))
for p in ('v1','v2'):dynamics(p,112,'fp');wedge(p,112,'crescendo',4);wedge(p,112,'stop',10)
CHECKPOINT=112

# PDF127 / printed126, mm113–120; the 5/8 meter continues.
REVIEWED_PAGES[127]=(113,120);SYSTEMS.add(113);KEY_CHANGES[113]=-3
for p in ('bs1','bs2','vc','cb'):
 for m,a,b in [(113,'D3','A2'),(114,'D3','A2'),(115,'F2','C3'),(116,'F2','C3'),(117,'C3','G2'),(118,'C3','G2'),(119,'G3' if p in ('bs1','bs2','cb') else 'G2','D3' if p in ('bs1','bs2','cb') else 'D2')]:
  put(p,m,f'{a}:e'+(':st' if p in ('bs1','bs2') else '')+' r:e r:e '+b+(':e:st r:e' if p in ('bs1','bs2') else ':q'))
 put(p,120,'G2:e'+(':st' if p in ('bs1','bs2') else '')+' r:e r:e '+('B2' if p=='bs1' else 'D2' if p=='bs2' else 'D3')+':q:ten')
for p in ('bs1','bs2'):dynamics(p,113,'mf')
for p in ('vc','cb'):direction(p,113,'string-technique','pizz.');direction(p,120,'string-technique','arco',6)
words('vc',113,'unis.')
for m,a,b in [(113,'D2','A1'),(114,'D2','A1'),(115,'F1','C2'),(116,'F1','C2'),(117,'C2','G1'),(118,'C2','G1'),(119,'G2','D2')]:put('tu',m,f'{a}:e:st r:e r:e {b}:e:st r:e')
put('tu',120,'G1:e:st r:e r:e D2:q:ten');dynamics('tu',113,'mf')
def pulse5(p,m,n,last=None):put(p,m,f'r:e {n}:e:st {n}:e:st r:e {last or n}:e:st')
for m,a,b,c in [(113,'A3','F3','D3'),(114,'A3','F3','D3'),(115,'Ab3','F3','C3'),(116,'Ab3','F3','C3'),(117,'G3','Eb3','C3'),(118,'G3','Eb3','C3'),(119,'B3','G3','D3')]:
 for p,n in [('tb1',a),('tb2',b),('bt',c)]:pulse5(p,m,n)
for p,a,b in [('tb1','B3','G3'),('tb2','G3','D3'),('bt','D3','B2')]:put(p,120,f'r:e {a}:e:st {a}:e:st {b}:q:ten')
for p in ('tb1','tb2','bt'):dynamics(p,113,'mf')
def decorate5(p,m,a,b,c,last_quarter=False):
 put(p,m,f'r:e {a}:s:ss {b}:s:se {a}:e:st '+(f'{c}:q:ten' if last_quarter else f'r:e {c}:e:st'))
for p in ('hn12','hn34'):
 for m,a,b,c in [(113,'C5+E5','D5+F#5','A4+C5'),(114,'C5+E5','D5+F#5','A4+C5'),(115,'C5+Eb5','D5+F5','G4+C5'),(116,'C5+Eb5','D5+F5','G4+C5'),(117,'Bb4+D5','C5+Eb5','G4+Bb4'),(118,'Bb4+D5','C5+Eb5','G4+Bb4'),(119,'Bb4+D5','C5+Eb5','F#4+A4')]:decorate5(p,m,a,b,c)
 decorate5(p,120,'Bb4+D5','C5+Eb5','Bb4+D5' if p=='hn12' else 'F#4+D5',True);dynamics(p,113,'mf')
for p in ('tr1','tr2','tr3'):
 put(p,115,'G4:q. Bb4:e:ss D5:e:se');put(p,116,'D5:e:ss Bb4:e. D5:s:se F5:q');dynamics(p,115,'f')
for p,a,b,c in [('fl1','C6','Bb5','G5'),('fl2','C6','Bb5','G5'),('ob1','C6','Bb5','G5'),('ob2','G5','F5','C5'),('cl1','D5','C5','G4'),('cl2','A4','G4','D4')]:
 put(p,117,four_six(a)+f' {a}:e:st {b}:e:st {b}:e:st');
 for e in data[p][117][1][:4]:e['art']='staccato';e['articulations']=['staccato']
 put(p,118,f'{c}:e:st {c}:e:st {b}:e:st {a}:e:st {c}:e:st');dynamics(p,117,'f')
for p,o in [('fl1',6),('fl2',6),('ob1',5),('ob2',5)]:put(p,120,join(seq('r:q r:e'),tri(f'F{o}:s:ss Eb{o}:s D{o}:s'),tri(f'C{o}:s B{o-1}:s A{o-1}:s:se')))
for p in ('cl1','cl2'):put(p,120,join(seq('r:q r:e'),tri('G5:s:ss F5:s E5:s'),tri('D5:s C#5:s B4:s:se')))
for p in ('fl1','fl2','ob1','ob2','cl1','cl2'):wedge(p,120,'diminuendo',6);wedge(p,120,'stop',10)
for m in range(113,120):put('bd',m,'u:e r:e r:e u:e r:e');put('bells',m,'r:e u:s u:s u:e r:e u:e')
put('bd',120,'u:e r:e r:q r:e');put('bells',120,'r:e u:s u:s u:e r:q')
for p in ('bd','bells'):dynamics(p,113,'mf')
put('cy',113,'u:q:te r:q r:e');dynamics('cy',113,'mf')
put('cy',117,'u:e:acc u:s u:s u:e:acc u:e u:e:acc');data['cy'][117][1][-2]['trem']=1
put('cy',118,'r:e u:s u:s u:e:acc u:e u:e:acc');data['cy'][118][1][-2]['trem']=1
words('cy',117,'Tambourine');dynamics('cy',117,'mf');PERCUSSION_MIDI_CHANGES['cy',117]=54
put('xy',115,'Ab4:e G4:e Ab4:e C5:e D5:e:ts');put('xy',116,join(seq('D5:e:te C5:e G5:e'),tri('F5:e C5:e Ab4:e')));words('xy',115,'Glock.');dynamics('xy',115,'mf');TRANSPOSE_CHANGES['xy',115]=(0,0,2)
put('hp',113,'A5:e r:e r:q r:e');dynamics('hp',113,'mf')
put('hp',115,'F3:s:ss C4:s Ab4:s Bb4:s C5:s F5:s:se G4:s:ss Ab4:s F4:s C4:s:se');data['hp'][115][1][0]['staff']=2
put('hp',116,seq('F3:s:ss C4:s Ab4:s Bb4:s C5:s F5:s:se D6:e')+[{'forward':True,'dur':2}]);data['hp'][116][1][0]['staff']=2
for m in (115,116):HIDDEN_RESTS.add(('hp',m,2))
dynamics('hp',115,'mf');words('hp',116,'gliss.',8)
for p,m,s,ls in [('vo2',113,'D4:e E4:e F4:e G4:e F4:e',['え','い','ゆ','う','に']),('vo2',114,'B4:e A4:e B4:e D4:q',['し','れ','ん','を']),('vo1',115,'C4:e D4:e Eb4:e F4:e Eb4:e',['せ','い','じゃ','に','ゆ']),('vo1',116,'Bb4:e Ab4:e G4:e Ab4:q',['う','わ','く','を']),('vo2',117,'C5:q Bb4:e C5:q',['あ','ん','た']),('vo2',118,'C5:e Db5:e C5:s Bb4:s C5:q',['に','あ','く','ま','を']),('vo1',119,'D4:e E4:e D4:e Ab4:e G4:e',['わ','た','し','に','は']),('vo1',120,'B4:e C5:e B4:e D5:q',['あ','く','ま','を'])]:put(p,m,s);lyrics(p,m,ls)
put('v1',113,'A5:q. D5:q:ts');put('v1',114,'D5:q.:te A5:q');wedge('v1',113,'diminuendo');wedge('v1',113,'stop',6);dynamics('v1',113,'mf',6)
put('v1',115,'Ab5:e:ss G5:e Ab5:e:se C6:e:ss D6:e:ts');put('v1',116,join(seq('D6:e:te C6:e G6:e:se'),tri('F6:e:ss C6:e Ab5:e:se')));dynamics('v1',115,'f');words('v1',115,'espress.')
put('v1',117,'G5:h:ts G5:e:te:ts');put('v1',118,'G5:q.:te C5:q');wedge('v1',117,'diminuendo');wedge('v1',118,'stop',10);dynamics('v1',118,'mf',10)
put('v1',119,'B3:q:ss C4:e:se D4:s:ss E4:s F#4:e:ts');put('v1',120,join(seq('F#4:e:te:se G4:e:ss F5:e'),tri('F5:s Eb5:s D5:s'),tri('C5:s B4:s A4:s:se')));dynamics('v1',119,'f')
for m,a,b,c in [(113,'F4+A4','G4+B4','D4+F4'),(114,'F4+A4','G4+B4','D4+F4'),(115,'F4+Ab4','G4+Bb4','C4+F4'),(116,'F4+Ab4','G4+Bb4','C4+F4'),(117,'E4+G4','F4+Ab4','C4+E4'),(118,'E4+G4','F4+Ab4','C4+E4')]:decorate5('v2',m,a,b,c)
words('v2',113,'div.');words('v2',115,'simile');words('v2',119,'unis.');put('v2',119,'r:e B3:e:st C4:e:st r:e D4:e:st');put('v2',120,'r:e D4:e:st D4:e:st B3:q:ten')
for m,a,b in [(113,'A3+D4','F3+A3'),(114,'A3+D4','F3+A3'),(115,'Ab3+C4','F3+Ab3'),(116,'Ab3+C4','F3+Ab3'),(117,'G3+C4','Eb3+G3'),(118,'G3+C4','Eb3+G3'),(119,'D3+G3','G3+B3')]:pulse5('va',m,a,b)
put('va',120,'r:e G3+B3:e:st G3+B3:e:st G3:q:ten');words('va',115,'simile');words('va',120,'unis.',6)
CHECKPOINT=120

# PDF128 / printed127, mm121–127.
REVIEWED_PAGES[128]=(121,127);SYSTEMS.add(121);REHEARSALS[121]='D';TEMPOS.update({121:95,124:85});TIME_CHANGES.update({121:(3,4),125:(2,4),126:(6,8)});KEY_CHANGES[126]=0
put('bells',121,'r:h.');clef('bells',121,'G2');TRANSPOSE_CHANGES['bells',121]=(0,0,0)
put('xy',121,'u:h.');clef('xy',121,'percussion');TRANSPOSE_CHANGES['xy',121]=(0,0,0);words('xy',121,'T-tam');dynamics('xy',121,'mf');PERCUSSION_MIDI_CHANGES['xy',121]=52
for p in ('hp','pf'):
 for m,notes in [(121,'C6:s:ss Ab5:s F5:s C5:s:se'),(122,'C6:s:ss A5:s E5:s C5:s:se'),(123,'C6:s:ss Ab5:s Eb5:s C5:s:se')]:put(p,m,seq(notes)*3)
 dynamics(p,121,'mf')
put('hp',124,'Cb5+Eb5+Bb5:h.')
for m,n in [(121,'F1+F2'),(122,'A1+A2'),(123,'G1+G2'),(124,'E1+E2')]:put('pf',m,n+':h.',2)
# The source explicitly leaves the cluster's pitches ad libitum.
put('pf',124,'u:h.');data['pf'][124][1][0]['notehead']='square';words('pf',124,'Cluster ad lib. →')
put('pf',125,'slash:h')
for p,ns in [('v1',['Ab4','C5','Eb5']),('v2',['C4','E4','G4']),('va',['F3+Ab3','E3+B3','G3+C4']),('vc',['F2+C3','A2+C3','G2+Eb3']),('cb',['F3','A2','G2'])]:
 for m,n in enumerate(ns,121):put(p,m,n+':h.')
 dynamics(p,121,'mf')
for p in ('va','vc'):words(p,121,'div.')
for p,n in [('v1','Bb5'),('v2','B4'),('va','G3+Eb4'),('vc','B2+E3'),('cb','E2+B2')]:
 put(p,124,n+':h.:ts');put(p,125,n+':h:te');wedge(p,124,'crescendo');wedge(p,125,'stop',8)
words('cb',124,'div.')
for m,s in [(124,'E2:h.'),(125,'E2:h')]:put('ti',m,s);data['ti'][m][1][0]['trill']=True
dynamics('ti',124,'p');wedge('ti',124,'crescendo',2);words('ti',125,'molto');wedge('ti',125,'stop',8)
put('cy',124,'u:h.:tr:ts');put('cy',125,'u:h:tr:te:ts');put('cy',126,'u:q:te r:e r:q.');words('cy',124,'S.Cym.');dynamics('cy',124,'p');wedge('cy',124,'crescendo',2);words('cy',125,'molto');wedge('cy',125,'stop',8);dynamics('cy',126,'f');PERCUSSION_MIDI_CHANGES['cy',124]=57
put('xy',126,'u:h.')
TRANSPOSE_CHANGES['fl2',126]=(0,0,0);words('fl2',126,'Fl.')
for p,a,b,c,d in [('fl1','B5','A5','G5','F#5'),('fl2','B5','A5','G5','F#5'),('ob1','B5','A5','G5','F#5'),('ob2','B5','A5','G5','F#5'),('cl1','C#5','B4','A4','G#4'),('cl2','C#5','B4','A4','G#4'),('hn12','F#4','E4','D4','C#4'),('hn34','F#4','E4','D4','C#4'),('tb1','F#3','F#3','G3','F#3'),('tb2','E3','E3','E3','F#3'),('bt','B2','B2','B2','B2'),('pf','B4+B5','A4+A5','G4+G5','F#4+F#5')]:
 put(p,126,f'{a}:q. {b}:q.');put(p,127,f'{c}:q. {d}:q.');dynamics(p,126,'ff' if p.startswith('hn') else 'f')
for p in ('hn12','hn34'):words(p,126,'a2')
for p,n in [('bs1','B2'),('bs2','B1'),('tu','B1'),('cb','B2'),('va','B3+B4')]:
 put(p,126,n+':h.:ts'+(':tr' if p=='va' else ''));put(p,127,n+':h.:te'+(':tr' if p=='va' else ''));dynamics(p,126,'f')
words('cb',126,'unis.')
for m in (126,127):put('ti',m,'B2:e r:e r:e B2:e r:e r:e');put('pf',m,'B0+B1:q. B0+B1:q.',2);putv('vc',m,2,'B2:h.')
dynamics('ti',126,'f');put('vc',126,'B3:q.:tr:ss A3:q.:tr:se');put('vc',127,'G3:q.:tr:ss F#3:q.:tr:se');dynamics('vc',126,'f')
put('vo1',126,'D#4:e E4:e D#4:e F#4:e G4:e F#4:e');lyrics('vo1',126,['そ','し','て','み','な','も'])
put('vo1',127,'A4:e G4:e F#4:e D4:q.');lyrics('vo1',127,['よ','う','つ','せ'])
put('v1',126,'B5:h.');put('v1',127,'B5:q:ss C6:e:se B5:e:ss F#5:e A5:e:se');dynamics('v1',126,'f')
put('v2',126,'D#5:e:ss E5:e D#5:e:se F#5:e:ss G5:e F#5:e:se');put('v2',127,'A5:e:ss G5:e F#5:e:se D5:q.');dynamics('v2',126,'f')
CHECKPOINT=127

# PDF129 / printed128, mm128–134.
REVIEWED_PAGES[129]=(128,134);SYSTEMS.add(128);TIME_CHANGES.update({130:(3,4),134:(5,4)});TEMPOS.update({130:73,134:69});words('fl1',129,'rit.')
for p in ('fl1','fl2','ob1','ob2'):
 put(p,128,'A5:e:ss B5:e A5:e:se A5:e:ss B5:e A5:e:se');put(p,129,'C6:e:ss B5:e C6:e:se '+('G#5' if p=='ob2' else 'D6')+':q.')
for p in ('cl1','cl2','tr1','tr2'):
 put(p,128,'B4:e:ss '+('C5' if p.startswith('cl') else 'C#5')+':e B4:e:se B4:e:ss '+('C5' if p.startswith('cl') else 'C#5')+':e B4:e:se')
 put(p,129,'D5:e:ss '+('C5' if p.startswith('cl') else 'C#5')+':e D5:e:se '+('F#4' if p=='cl2' else 'E5')+':q.')
 put(p,130,'D5:q '+('C5' if p.startswith('cl') else 'C#5')+':q D5:q');put(p,131,'F#4:q B4:h');wedge(p,131,'diminuendo',8);wedge(p,131,'stop',12)
for p in ('tr1','tr2','tr3'):dynamics(p,128,'f')
put('tr3',128,'B4:e:ss C#5:e B4:e:se B4:e:ss C#5:e B4:e:se');put('tr3',129,'B4:e:ss F#4:e B4:e:se A#4:q.');put('tr3',130,'D5:q C#5:q D5:q');put('tr3',131,'F#4:q B4:h');wedge('tr3',131,'diminuendo',8);wedge('tr3',131,'stop',12)
for p,s128,s129,n in [
 ('bs1','r:e E3:e:acc C3:e:acc F#2:q.:acc','r:e E3:e:acc A3:e:acc E3:q.:acc','C3'),
 ('bs2','r:e E3:e:acc C3:e:acc F#2:q.:acc','r:e E2:e:acc A2:e:acc E2:q.:acc','F2'),
 ('tb1','r:e E3:e:acc C3:e:acc A3:q.:acc','r:e E3:e:acc A3:e:acc G#3:q.:acc','F3'),
 ('tb2','r:e E3:e:acc C3:e:acc D#3:q.:acc','r:e E3:e:acc A3:e:acc D3:q.:acc','C3'),
 ('bt','r:e E3:e:acc C3:e:acc F#2:q.:acc','r:e E2:e:acc A2:e:acc B2:q.:acc','F2'),
 ('tu','r:e E2:e:acc C2:e:acc F#1:q.:acc','r:e E1:e:acc A1:e:acc E2:q.:acc','F1')]:
 put(p,128,s128);put(p,129,s129);put(p,130,n+':h.:ts');put(p,131,n+':h.:te');wedge(p,131,'diminuendo',8);wedge(p,131,'stop',12)
for p,n in [('hn12','E4'),('hn34','C4')]:
 put(p,128,'r:e E4:e:acc G4:e:acc C#5:q.:acc');put(p,129,'r:e A4:e:acc G4:e:acc F#4:q.:acc');put(p,130,'G4:q F#4:q G4:q');putv(p,130,2,n+':h.');put(p,131,'A4:h.');putv(p,131,2,n+':h.');wedge(p,131,'diminuendo',8);wedge(p,131,'stop',12)
put('ti',128,'r:e E3:e:acc E3:e:acc F#2:e:acc r:e r:e');put('ti',129,'r:e E3:e:acc E3:e:acc B2:q.:acc');data['ti'][129][1][-1]['trill']=True;put('ti',130,'F2:q:acc r:q r:q');put('ti',134,'A2:h. A2:h');
for e in data['ti'][134][1]:e['trill']=True
for p in ('ti','cy'):dynamics(p,134,'p');wedge(p,134,'crescendo',4);words(p,134,'molto',12)
put('cy',129,'u:h.:tr:ts');put('cy',130,'u:q:te r:q r:q');dynamics('cy',129,'mp');wedge('cy',129,'crescendo',2);wedge('cy',129,'stop',12);dynamics('cy',130,'f');put('cy',134,'u:h.:tr:ts u:h:tr:te:ts')
put('hp',129,seq('r:q r:e E3:e')+[{'forward':True,'dur':4}],2);data['hp'][129][2][2]['gliss_start']=True
put('hp',130,'C6:e r:e r:q r:q');data['hp'][130][1][0]['gliss_stop']=True;words('hp',129,'gliss.',6,2);dynamics('hp',129,'mp',6,2);wedge('hp',129,'crescendo',6,2);wedge('hp',129,'stop',12,2);dynamics('hp',130,'f');words('hp',129,'Harp pedals: D♮ C♮ B♮ | E♭ F♭ G♭ A♮')
put('pf',128,'A4+A5:e B4+B5:e A4+A5:e A4+A5:e B4+B5:e A4+A5:e');put('pf',129,'C5+C6:e B4+B5:e C5+C6:e D5+D6:q.');put('pf',130,'C5+C6:q B4+B5:q C5+C6:q');put('pf',131,'E4+E5:q A4+A5:h')
put('pf',128,'r:e E1+E2:e B0+B1:e F#1+F#2:q.',2);put('pf',129,'r:e E1+E2:e A1+A2:e E2+E3:q.',2);put('pf',130,'F1+F2:h.:ts',2);put('pf',131,'F1+F2:h.:te',2)
put('vo1',128,'A4:e B4:e A4:e A4:e B4:e A4:e');lyrics('vo1',128,['む','げ','ん','の','こ','の']);put('vo1',129,'C5:e B4:e C5:e D5:q.:ts');lyrics('vo1',129,['わ','た','し','を']);put('vo1',130,'D5:h.:te')
put('v1',128,'A5:e:ss B5:e A5:e:se A5:e:ss B5:e A5:e:se');put('v1',129,'C6:e:ss B5:e C6:e:se D6:q.');put('v1',130,'E6:h.');put('v1',131,'A5:h.');put('v1',132,'G5:h.');put('v1',133,'G5:h.:tr');put('v1',134,'r:q A5:h:ts A5:h:te:ts');dynamics('v1',134,'p',4);wedge('v1',134,'crescendo',8)
put('v2',128,'C5:e:ss D5:e C5:e:se C5:e:ss D5:e C5:e:se');put('v2',129,'E5:q. F#5:e:ss G#5:q:se');put('v2',130,'E5:h.');put('v2',131,'E5:q:ss C5:h:se');put('v2',132,'D5:h.');put('v2',133,'E5:h.:tr')
put('va',128,'E4:q. F#4:q.');putv('va',128,2,'A3:h.');put('va',129,'C4+A4:q. D4+G#4:q.');put('va',130,'C5:q:ss B4:q C5:q:se');words('va',130,'unis.');put('va',131,'E4:q:ss A4:h:se');put('va',132,'C5:h.');put('va',133,'B4:h.:tr')
put('vc',128,'r:e E3:e:acc C3:e:acc F#2+C#3:q.:acc');words('vc',128,'unis.');words('vc',128,'div.',6);put('vc',129,'r:e E2+E3:e:acc A2+A3:e:acc B2+G#3:q.:acc');put('vc',130,'A3:h E4:q:ts');words('vc',130,'unis.');put('vc',131,'E4:h:te B3:q');put('vc',132,'D4:q:ss G4:q A4:q:se');put('vc',133,'A4:h.:tr')
put('cb',128,'r:e E3:e:acc C3:e:acc F#2:q.:acc');put('cb',129,'r:e E2:e:acc A2:e:acc E3:q.:acc');put('cb',130,'F2+F3:h.:ts');put('cb',131,'F2+F3:h.:te');words('cb',130,'div.')
for p in ('v1','v2','va','vc'):dynamics(p,132,'mf');dynamics(p,133,'mp');wedge(p,133,'crescendo',4);wedge(p,133,'stop',12)
CHECKPOINT=134

# PDF130 / printed129, mm135–143 (the last two bars are tacet).
REVIEWED_PAGES[130]=(135,143);SYSTEMS.add(135);REHEARSALS[135]='E';TIME_CHANGES.update({135:(3,4),142:(4,4)});TEMPOS.update({140:67,142:71});words('fl1',142,'3rd Start')
for p in ('fl1','fl2','v1'):
 put(p,135,'A5:q'+(':te' if p=='v1' else '')+' G5:q C6:q');put(p,136,'D6:q E6:e C6:e D6:q');put(p,137,'C6:h B5:q')
for p in ('ob1','v2','bells'):
 put(p,135,'A4:q G4:q C5:q');put(p,136,'D5:q E5:e C5:e D5:q');put(p,137,'C5:h B4:q')
for p,ns135,ns136,ns137 in [
 ('ob2','E4:q D4:q G4:q','B4:q C5:e G4:e G4:q:ts','G4:q:te G4:q G4:q'),
 ('cl1','D4:q C#4:q F#4:q','C#5:q D5:e A4:e A4:q:ts','A4:q:te E4:h'),
 ('cl2','B3:q A3:q D4:q','E4:q F#4:e D4:e E4:q','D4:h C#4:q'),
 ('bs1','A3:q G3:q E3:q','C3:h F3:e:acc C3:e:acc','G3:e:acc A2:e:acc D3:q G3:q'),
 ('bs2','A2:q B2:q E2:q','F2:h G3:e:acc D3:e:acc','G3:e:acc A2:e:acc G2:q G2:q'),
 ('tr1','B4:q A4:q D5:q','E5:q F#5:e D5:e E5:q','D5:h C#5:q'),
 ('tr2','F#4:q E4:q A4:q','C#5:q D5:e B4:e B4:q:ts','B4:q:te B4:q A4:q'),
 ('tr3','D4:q C#4:q D4:q','G4:q F#4:e D4:e G4:q','G4:h E4:q'),
 ('tb1','A3:q G3:q C4:q','G3:h F3:e:acc C3:e:acc','G3:e:acc D3:e:acc A3:q B3:q'),
 ('tb2','E3:q D3:q G3:q','C3:h F3:e:acc C3:e:acc','G3:e:acc D3:e:acc D3:q G3:q'),
 ('bt','A2:q B2:q E2:q','F2:h G3:e:acc D3:e:acc','A3:e:acc B2:e:acc A2:q A2:q'),
 ('tu','A1:q B1:q E1:q','F1:h F2:e:acc C2:e:acc','G2:e:acc A1:e:acc G1:q G1:q'),
 ('va','C4:q B3:q D4:q','G3:q A3:q D4:q','F4:h D4:q'),
 ('vc','A2+E3:q B2+D3:q E2+C3:q','F2+C3:h G3:e:acc D3:e:acc','A3:e:acc B2:e:acc G2+D3:h'),
 ('cb','A2:q B2:q E2:q','F2:h G3:e:acc D3:e:acc','G3:e:acc A2:e:acc G2:h')]:
 put(p,135,ns135);put(p,136,ns136);put(p,137,ns137)
for p in ('hn12','hn34'):
 put(p,135,'G4:q F#4:q B4:q');words(p,135,'a2');put(p,136,'F#5:q G5:e D5:e D5:q:ts');putv(p,136,2,'A4:q B4:e G4:e A4:q');put(p,137,'D5:q:te A4:h');putv(p,137,2,'G4:h F#4:q')
for p,a,b in [('fl1','A5','E6'),('fl2','A5','G5'),('ob1','A4','E5'),('ob2','G4','A4'),('tr1','B4','F#5'),('tr2','A4','B4'),('tr3','E4','A4')]:put(p,138,f'{a}:h {b}:q:ts');put(p,139,b+':h.:te')
for p,n in [('cl1','E4'),('cl2','B3'),('bs1','E3'),('bs2','A2'),('hn12','E4+A4'),('hn34','E4+A4'),('tb1','G3'),('tb2','E3'),('bt','A2'),('tu','A1'),('v1','A5'),('v2','A4'),('va','D4'),('vc','A2+G3'),('cb','A2')]:put(p,138,n+':h.:ts');put(p,139,n+':h.:te')
for p,n in [('fl1','A6'),('fl2','C6'),('ob1','A5'),('ob2','D5'),('cl1','B4'),('cl2','D4'),('bs1','A3'),('bs2','A2'),('hn12','G4+B4'),('hn34','E4+B4'),('tr1','B5'),('tr2','D5'),('tr3','B4'),('tb1','A3'),('tb2','E3'),('bt','A2'),('tu','A1'),('v1','A6'),('v2','A5'),('va','C4+A4'),('vc','A2+E3'),('cb','A2')]:
 put(p,140,n+':h.:ts');put(p,141,n+':h.:te');dynamics(p,135,'ff' if p.startswith('hn') else 'f');words(p,135,'pesante');wedge(p,139,'crescendo');wedge(p,139,'stop',12);dynamics(p,140,'sfz');dynamics(p,140,'mp');wedge(p,140,'crescendo',2);wedge(p,141,'stop',12);dynamics(p,141,'mf',12)
words('va',140,'div.');words('vc',135,'div.');words('vc',136,'unis.',8);words('vc',137,'div.',4);words('cb',135,'unis.')
put('ti',135,'A2:q r:q r:q');put('cy',135,'u:q:te r:q r:q');put('xy',135,'u:h.');
for p in ('ti','cy','xy'):dynamics(p,135,'f')
put('xy',142,'r:w');clef('xy',142,'G2')
for m in (138,139):put('bells',m,'A4:q E4:h')
for m in (140,141):put('bells',m,'A4:h.')
words('bells',135,'T.Bells');dynamics('bells',135,'f');words('bells',135,'pesante');dynamics('bells',140,'mp')
put('pf',135,'A4+C5+A5:q B4+G5:q C5+E5+C6:q');put('pf',136,'D5+F5+D6:q E5+G5+E6:e C5+E5+C6:e D5+F5+D6:q');put('pf',137,'C5+F5+C6:h B4+D5+B5:q');put('pf',138,'A4+D5+A5:h.')
put('pf',135,'A1+A2:q B1+B2:q E1+E2:q',2);put('pf',136,'F1+F2:h F2+F3:e C2+C3:e',2);put('pf',137,'G2+G3:e A1+A2:e G1+G2:h',2)
for m in (138,139):put('pf',m,'A1+A2:h.',2)
def trem_pair(a,b,r):
 es=seq(f'{a}:{r} {b}:{r}')
 for e,t in zip(es,('start','stop')):e['dur']/=2;e['trem']=3;e['trem_type']=t
 return es
put('pf',140,seq('A5+C6+A6:h')+trem_pair('C6+A6','A5','q'));put('pf',140,seq('A1+A2:h')+trem_pair('A1','A2','q'),2)
put('pf',141,trem_pair('C6+A6','A5','h.'));put('pf',141,trem_pair('A1','A2','h.'),2)
dynamics('pf',135,'f');words('pf',135,'pesante');dynamics('pf',140,'mp');wedge('pf',140,'crescendo');wedge('pf',141,'stop',12);dynamics('pf',141,'mf',12)
CHECKPOINT=143

# PDF131 / printed130, mm144–158; omitted orchestral staves are tacet.
REVIEWED_PAGES[131]=(144,158);SYSTEMS.update({144,152});REHEARSALS.update({144:'A',155:'B'});TIME_CHANGES.update({145:(2,4),146:(4,4),147:(2,4),148:(4,4),149:(2,4),150:(4,4),153:(2,4),154:(4,4)});KEY_CHANGES[154]=-3;TEMPOS[154]=65
put('fl1',144,'r:h E6:h:ts');put('fl1',145,'E6:h:te:ts');put('fl1',146,'E6:w:te:ts');put('fl1',147,'E6:h:te');dynamics('fl1',144,'p',8);wedge('fl1',145,'crescendo');wedge('fl1',145,'stop',8);dynamics('fl1',146,'mp')
put('fl2',146,'D#6:h D6:h:ts');put('fl2',147,'D6:h:te');dynamics('fl2',146,'mp')
put('cl1',144,'G5:t:ss F#5:t C#5:t D5:t G#4:e G#4:h.:ts');put('cl1',145,'G#4:q:te:se r:q');dynamics('cl1',144,'mf');wedge('cl1',144,'diminuendo',12);wedge('cl1',145,'stop',4)
put('cl1',146,'G5:t:ss F#5:t C#5:t D5:t G#5:e:ts G#5:h.:te:ts');put('cl1',147,'G#5:h:te:se')
for p,n in [('bs1','F#3'),('hn12','C#4'),('hn34','D#4')]:put(p,146,n+':w:ts');put(p,147,n+':h:te');dynamics(p,146,'p')
words('hn12',146,'2.');words('hn34',146,'4.')
for p in ('fl1','fl2','cl1','bs1','hn12','hn34'):wedge(p,147,'diminuendo');wedge(p,147,'stop',8)
TRANSPOSE_CHANGES['ob2',144]=(-4,-7,0);PART_KEY_OFFSETS['ob2',144]=1
put('ob2',149,'B4:e:ss C#5:e D5:q');put('ob2',150,seq('D5:e')+tri('C#5:s B4:s A4:s')+seq('G#4:h.:se'));words('ob2',149,'English Horn');dynamics('ob2',149,'mf')
for p,held,notes in [('va','F#3','G3:e:ss Bb3:e Db4:e:se'),('vc','F#2','G2:e:ss Bb2:e Db3:e:se'),('cb','F#2','G2:e:ss Bb2:e Db3:e:se')]:put(p,148,seq(held+':h.')+tri(notes));dynamics(p,148,'mf')
words('va',148,'unis.');words('vc',148,'unis.')
for p,held,notes in [('v1','A#3','B3:e:ss C#4:e G#4:e:se'),('v2','A#3','B3:e:ss C#4:e G#4:e:se'),('va','A#3','B3:e:ss D#4:e A4:e:se'),('vc','A#2','B2:e:ss D#3:e A3:e:se'),('cb','A#2','B2:e:ss D#3:e A3:e:se')]:put(p,151,seq(held+':h.')+tri(notes))
for p in ('v1','v2'):dynamics(p,151,'mf')
put('cl2',152,'D3:e:ss D#3:e B3:h.:se');words('cl2',152,'B.Cl.');dynamics('cl2',152,'mf');wedge('cl2',152,'crescendo',4);wedge('cl2',152,'stop',16);TRANSPOSE_CHANGES['cl2',152]=(-1,-2,-1)
put('pf',153,tri('Bb5:s:ss C#6:s E6:s')+seq('A6:e:ts:se A6:q:te'));dynamics('pf',153,'mf');direction('pf',153,'pedal','start');direction('pf',153,'pedal','stop',8)
put('ob1',158,'r:h F5:h');wedge('ob1',158,'crescendo',8)
put('cl1',155,'D4:w:ss');put('cl1',156,'G4:w:ts');put('cl1',157,'G4:q:te Bb4:h C5:q:ts');put('cl1',158,'C5:h:te:se r:h');dynamics('cl1',155,'mf');wedge('cl1',158,'diminuendo');wedge('cl1',158,'stop',8)
put('hn12',154,'r:h r:q D4:q:ss');words('hn12',154,'1.',12);dynamics('hn12',154,'mf',12)
put('hn12',155,'Bb4:h:ts Bb4:e:te:se C5:e:ss A4:e G4:e');put('hn12',156,'A4:h:ts A4:e:te:se Bb4:e:ss G4:e F4:e');put('hn12',157,'Eb4:q F4:e G4:e A4:q D4:e Eb4:e');put('hn12',158,'D4:h:se r:h');wedge('hn12',158,'diminuendo');wedge('hn12',158,'stop',8)
for m,upper,lower in [
 (155,'r:e G3:e:ss E4:e G3:e:se r:e E3:e:ss A3:e C4:e:se','C3:q r:q A2:q r:q'),
 (156,'r:e F3:e:ss Bb3:e F3:e:se r:e D3:e:ss G3:e Bb3:e:se','B2:q r:q G2:q r:q'),
 (157,'r:e G3:e:ss D4:e G3:e:se r:e E3:e:ss A3:e C4:e:se','F2:q r:q B2:q r:q')]:
 put('hp',m,upper,2);putv('hp',m,3,lower,2)
put('hp',158,[{'forward':True,'dur':2}]+seq('C4:e:ss Eb4:e Ab4:e Eb4:q:se r:q'));put('hp',158,'E2:q r:q r:h',2);dynamics('hp',155,'mf',0,2)
# E and B in the harp are flattened by the source key signature.
for m in (155,156,157):
 for e in data['hp'][m][2]:
  if 'pitch' in e:e['pitch']=e['pitch'].replace('E3','Eb3').replace('E4','Eb4')
 for e in EXTRA_VOICES['hp',m,2,3]:
  if 'pitch' in e:e['pitch']=e['pitch'].replace('B2','Bb2')
# The printed bass line at 158 is E-flat.
data['hp'][158][2][0]['pitch']='Eb2'
put('v1',154,'D4:w:ts');put('v1',155,'D4:w:te');put('v1',156,'F4:w:ts');put('v1',157,'F4:q:te A4:h Bb4:q:ts');put('v1',158,'Bb4:w:te')
put('v2',154,'C4:w:ts');put('v2',155,'C4:h:te:ss Bb3:h:se');put('v2',156,'Bb3:q:ss C4:h.:se');put('v2',157,'D4:h:ss G4:h:se');put('v2',158,'G4:h r:h')
# Concert E-flat major: the violin's A is flat.
data['v1'][157][1][1]['pitch']='Ab4'
for p in ('v1','v2'):dynamics(p,154,'pp');wedge(p,154,'crescendo',4);wedge(p,154,'stop',16);dynamics(p,155,'p')
for m,s in [(155,'Eb3:q:ss D3:q Eb3:q F3:q:se'),(156,'D3:q:ss A3:q G3:q D3:q:se'),(157,'Eb3:q:ss Bb3:q A3:q D4:q:se'),(158,'D4:q:ss Bb3:q:se r:h')]:put('va',m,s.replace('A3','Ab3'))
for m,s in [(155,'C3:h:ss A2:h:se'),(156,'B2:h:ss G2:h:se'),(157,'F2:h:ss B2:h:se'),(158,'E3:h r:h')]:put('vc',m,s.replace('A2','Ab2').replace('B2','Bb2').replace('E3','Eb3'))
for p in ('va','vc'):dynamics(p,155,'p')
CHECKPOINT=158

# PDF132 / printed131, mm159–162.
REVIEWED_PAGES[132]=(159,162);SYSTEMS.add(159);TEMPOS[159]=67;words('fl1',162,'rit.',12)
put('ob1',159,'E5:q.:ss D5:s C5:s D5:e E5:e A4:e G5:e');put('ob1',160,'G5:e F5:s E5:s F5:h.:se');dynamics('ob1',159,'mf');wedge('ob1',160,'diminuendo',8);wedge('ob1',160,'stop',16);wedge('ob1',158,'stop',16)
put('cl1',160,'r:h G4:q:ss A4:q:se');put('cl1',161,'A4:h:ss A4:h');put('cl1',162,'G4:w:se')
put('cl2',160,'r:h E4:h');words('cl2',160,'Cl.');TRANSPOSE_CHANGES['cl2',160]=(-1,-2,0);put('cl2',161,tri('F4:e:ss E4:e F4:e:se')+seq('F4:q F4:q')+tri('F4:e:ss E4:e F4:e:se'));put('cl2',162,'D4:w')
put('bs1',160,'r:h A3:q:ss F3:q:se');put('bs1',161,'G3:h:ss G3:h');put('bs1',162,'F3:w:se')
put('bs2',160,'r:h B2:h');put('bs2',161,'C3:h:ss Bb2:h');put('bs2',162,'A2:w:se')
for p in ('hn12','hn34'):
 put(p,161,tri('Bb4:e:ss A4:e Bb4:e:se')+seq('D4:h')+tri('Bb4:e:ss A4:e Bb4:e:se'));put(p,162,'C5:q G4:q '+('G4+E5' if p=='hn12' else 'C5')+':h');dynamics(p,161,'mf')
words('hn12',161,'a2');words('hn34',161,'3.')
put('tb1',159,seq('A3:h')+tri('A3:e:ss G3:e A3:e:se')+seq('A3:q'));put('tb1',160,'A3:h F4:q:ss D4:q:se');put('tb1',161,'C4:h C4:h');put('tb1',162,'C4:w')
put('tb2',159,'G3:h F3:h');put('tb2',160,'G3:h A3:q:ss G3:q:se');put('tb2',161,'F3:h F3:h');put('tb2',162,'G3:w')
put('bt',159,'C3:h C3:h');put('bt',160,'C3:h B2:q B2:q');put('bt',161,'G2:h Bb2:h');put('bt',162,'A2:w')
put('tu',160,'r:h B1:h');put('tu',161,'C2:h Bb1:h');put('tu',162,'A1:w')
for p in ('tb1','tb2','bt'):dynamics(p,159,'mp')
for p in ('cl1','cl2','bs1','bs2','tb1','tb2','bt','tu'):wedge(p,160,'crescendo',8);wedge(p,160,'stop',16);dynamics(p,161,'mf')
for p in ('cl1','cl2','bs1','bs2','hn12','hn34','tb1','tb2','bt','tu'):wedge(p,162,'diminuendo',12);wedge(p,162,'stop',16)
put('cy',160,'r:h u:h:tr:ts');put('cy',161,'u:q:te r:q r:h');dynamics('cy',160,'p',8);wedge('cy',160,'crescendo',8);wedge('cy',160,'stop',16);dynamics('cy',161,'mf')
fm_arp=sext('r:s Ab3:s:ss C4:s F4:s Ab4:s C5:s')+sext('F5:s:acc C5:s Ab4:s F4:s C4:s Ab3:s:se')
for p in ('hp','pf'):
 put(p,159,fm_arp*2);dynamics(p,159,'mf');put(p,159,'F3:h Eb3:h',2)
put('pf',160,fm_arp+seq('r:q F3+B3+D4:q'));put('pf',160,'D3:h B1+B2:h',2)
hp_cross=sext('r:s F3:s:ss Ab3:s B3:s D4:s A4:s:se');hp_cross[1]['staff']=2
put('hp',160,fm_arp+hp_cross+[{'forward':True,'dur':4}]);put('hp',160,seq('D3:h B2:q B3:e')+[{'forward':True,'dur':2}],2);data['hp'][160][2][2]['gliss_start']=True;words('hp',160,'gliss.',12)
for m,ns in [(161,['C6:s:acc:ss G5:s Eb5:s C5:s G4:s C4:s:se']*2+['C6:s:acc:ss G5:s Eb5:s C5:s G4:s Bb3:s:se']*2)]:put('hp',m,[e for s in ns for e in sext(s)])
data['hp'][161][1][0]['gliss_stop']=True
put('hp',162,sext('A5:s:acc:ss F5:s C5:s A4:s F4:s C4:s:se')+sext('A3:s:ss F4:s C5:s F4:s C5:s F5:s')+seq('A5:h:se'))
pf_fall=tri('C6:s:acc:ss G5:s Eb5:s')+seq('C5:e:se')
put('pf',161,pf_fall*4);put('pf',161,'C2+C3:h Bb1+Bb2:h',2);putv('pf',161,3,'r:q G3+C4+Eb4:q r:q G3+C4+Eb4:q',2)
put('pf',162,tri('A5:s:ss F5:s C5:s')+seq('A4:e:se')+sext('A3:s:ss F4:s C5:s F4:s C5:s F5:s:se')+seq('A4+C5+F5+A5:h'));data['pf'][162][1][-1]['arpeggiate']=True;put('pf',162,'A1+A2:w',2)
put('v1',159,seq('Ab4:q')+tri('C4:e:ss F4:e Ab4:e:se')+seq('C5:q')+tri('F4:e:ss Ab4:e C5:e:se'))
put('v1',160,seq('F5:q')+quint('Ab4:s:ss C5:s F5:s Ab5:s C6:s')+seq('F6:q:se')+tri('D6:e:ss B5:e G5:e:se'));put('v1',161,'C6:q G6:h C6:q');put('v1',162,'F6:w')
put('v2',159,'C4:q:ss A3:q:se F4:q:ss C4:q:se');put('v2',160,'A4:q:ss F4:q:se D5:q:ss F5:q:se');put('v2',161,seq('E5:q')+tri('F5:e:ss E5:e D5:e:se')+seq('E5:h'));put('v2',162,tri('A5:e:ss G5:e A5:e:se')+seq('C5:q C6:h'))
put('va',159,seq('F3:h')+tri('A3:e:ss G3:e A3:e:se')+seq('A3:q'));put('va',160,tri('B3:e:ss A3:e B3:e:se')+seq('D4:q')+tri('B3:e:ss D4:e F4:e:se')+seq('B4:q'))
put('va',161,seq('G4:q:ss E4:q:se')+tri('C5:e:ss B4:e C5:e:se')+seq('G5:q'));put('va',162,'C5:q:ss A4:q:se F5:h')
put('vc',159,'C3:h C3:h');put('vc',160,'D3:q:ss A3:q:se F3:q:ss D4:q:se');putv('vc',160,2,'r:h B2:h');words('vc',160,'div.',8)
put('vc',161,tri('E4:e:ss D4:e E4:e:se')+seq('G3:h')+tri('E4:e:ss D4:e E4:e:se'));putv('vc',161,2,'C2:q:ss G2:q:se Bb2:h');put('vc',162,'F4:q:ss C4:q:se A4:h');putv('vc',162,2,'A2:q:ss F3:q:se C4:h')
put('cb',159,'F3:h:ss Eb3:h:se');put('cb',160,'D3:h:ss B2:h:se');put('cb',161,'C3:h Bb2:h');put('cb',162,'A2:w')
# Apply the printed E-flat-major accidentals, retaining explicit naturals in 160/162.
for m in (159,160,161):
 for p in ('v2','va','vc'):
  for e in data[p][m][1]:
   if 'pitch' not in e:continue
   e['pitch']=e['pitch'].replace('E5','Eb5').replace('E4','Eb4').replace('A3','Ab3').replace('A4','Ab4')
   if p=='va' and m==160:
    # The third-beat B3 and final B4 carry explicit naturals.
    if e.get('pitch')=='B3' and data[p][m][1].index(e)<3:e['pitch']='Bb3'
   else:e['pitch']=e['pitch'].replace('B4','Bb4').replace('B3','Bb3')
# Violin II has explicit A-naturals only in 162, and viola likewise.
for p in ('v1','v2','va','vc','cb'):dynamics(p,159,'mf');words(p,159,'espress.');words(p,160,'cresc.');dynamics(p,161,'f');wedge(p,162,'diminuendo',12);wedge(p,162,'stop',16)
CHECKPOINT=162

# PDF133 / printed132, mm163–168; mm164–165 are tacet.
REVIEWED_PAGES[133]=(163,168);SYSTEMS.add(163);TEMPOS.update({163:59,164:80,166:77});KEY_CHANGES[166]=-2;REHEARSALS[167]='C'
for p,n in [('v1','A6'),('v2','A5'),('va','A4')]:put(p,163,n+':w');dynamics(p,163,'mp');wedge(p,163,'crescendo',4);wedge(p,163,'stop',16)
TRANSPOSE_CHANGES['fl2',166]=(0,0,1);words('fl2',166,'Picc.');TRANSPOSE_CHANGES['ob2',166]=(0,0,0);PART_KEY_OFFSETS['ob2',166]=0;words('ob2',166,'Ob.')
for p,a,b in [('fl1','Bb5','A5'),('fl2','Bb5','A5'),('ob1','Bb5','A5'),('ob2','Bb4','A4'),('cl1','C5','B4'),('cl2','C4','B3'),('bs1','Bb3','A3'),('bs2','Bb2','A2'),('hn12','F3+F4','E3+E4'),('hn34','F3+F4','E3+E4'),('tr1','C5','B4'),('tr2','C5','B4'),('tr3','C5','B4'),('tb1','Bb3','A3'),('tb2','Bb3','A3'),('bt','Bb2','A2'),('tu','Bb1','A1'),('ti','Bb2','Bb2'),('pf','Bb4+Bb5','A4+A5'),('v1','Bb5','A5'),('v2','Bb4','A4'),('va','Bb3','A3'),('vc','Bb2','A2'),('cb','Bb2','A2')]:
 put(p,166,f'r:h {a}:q:acc:st {b}:q:acc:st');dynamics(p,166,'f')
words('vc',166,'unis.');put('pf',166,'r:h Bb1+Bb2:q:acc:st A1+A2:q:acc:st',2)
def flute_motif(top,mid,lo,bottom):return tri(f'{top}:s:ss {mid}:s {lo}:s')+seq(f'{bottom}:e:st:se r:e')+tri(f'{bottom}:s:ss {lo}:s {mid}:s:se')
for p in ('fl1','fl2'):
 put(p,167,flute_motif('G6','Eb6','C6','G5')*2);put(p,168,flute_motif('G6','D6','Bb5','G5')*2)
for p,a,b,c in [('ob1','G4','Eb5','D5'),('ob2','G4','C5','D5'),('cl1','A3','F4','E4'),('cl2','A3','F4','E4'),('tr1','A4','F5','E5'),('tr2','A4','D5','C5'),('tr3','A4','A4','A4'),('v1','G5','Eb6','D6'),('v2','G4','Eb5','D5'),('va','G3','Eb4','D4')]:
 put(p,167,f'{a}:q {b}:h.');put(p,168,f'{a}:q {c}:h.')
for p in ('v1','v2','va'):words(p,167,'espress.')
for p,hold in [('bs1','G3'),('tb1','C4'),('tb2','Eb3')]:put(p,167,seq(hold+':h. r:e')+tri('D4:s:st C4:s:st Bb3:s:st'))
for p in ('bs2','bt'):put(p,167,seq('G2:h. r:e')+tri('C3:s:st Bb2:s:st A2:s:st'))
for p in ('vc','cb'):put(p,167,seq('G2:h.:ts G2:e:te')+tri('C3:s:st Bb2:s:st A2:s:st'))
for p,n in [('bs1','G3'),('tb1','C4'),('tb2','D3')]:put(p,168,seq(n+':h')+sext('Bb3:s:st A3:s:st G3:s:st A3:s:st Bb3:s:st G3:s:st')+seq('C4:e:acc A3:e:acc'))
for p in ('bs2','bt','vc','cb'):put(p,168,seq('G2:h')+sext('Bb2:s:st A2:s:st G2:s:st A2:s:st Bb2:s:st G2:s:st')+seq('C3:e:acc A2:e:acc'))
for p in ('hn12','hn34'):
 put(p,167,seq('D3+D4:q:acc:st r:q')+tri('F4:e E4:e F4:e')+seq('B3:q'));words(p,167,'a2',8);put(p,168,'r:q B3:q E4:q B4:q')
# Horns in F have B-flat in their F-major key signature.
for p in ('hn12','hn34'):
 for m in (167,168):
  for e in data[p][m][1]:
   if 'pitch' in e:e['pitch']=e['pitch'].replace('B3','Bb3').replace('B4','Bb4')
put('tu',167,'G1:q:acc:st r:q r:h');put('ti',167,'G2:q r:q r:h')
put('bd',167,'u:q r:q r:h');words('bd',167,'C.Cyms.');dynamics('bd',167,'f');PERCUSSION_MIDI_CHANGES['bd',167]=57
TRANSPOSE_CHANGES['xy',167]=(0,0,2);words('xy',167,'Glock.');dynamics('xy',167,'f');put('xy',167,flute_motif('G5','Eb5','C5','G4')*2);put('xy',168,flute_motif('G5','D5','Bb4','G4')*2)
for p in ('hp','pf'):
 put(p,167,sext('G4:s:ss C5:s Eb5:s G5:s Eb5:s C5:s:se')*4);put(p,168,sext('G4:s:ss Bb4:s D5:s G5:s D5:s Bb4:s:se')*4)
dynamics('hp',167,'f')
for m in (167,168):put('pf',m,'G1+G2:w',2)
CHECKPOINT=168

# PDF134 / printed133, mm169–172.
REVIEWED_PAGES[134]=(169,172);SYSTEMS.add(169)
for p in ('fl1','fl2'):
 put(p,169,flute_motif('G6','Eb6','C6','G5')*2);put(p,170,flute_motif('G6','D6','Bb5','G5')*2);put(p,171,seq('r:h r:q')+sext('G5:s:ss A5:s Bb5:s C6:s D6:s Eb6:s:se'));put(p,172,'F6:h F6:q Eb6:q');data[p][172][1][0]['trill']=True
for p,a,b,c,d in [('ob1','C5','G5','Bb4','F5'),('ob2','C5','G5','Bb4','F5'),('cl1','D4','A4','C4','G4'),('cl2','D4','A4','C4','G4'),('tr1','D5','A5','C5','G5'),('tr2','D5','E5','C5','D5'),('tr3','D5','D5','C5','C5'),('v1','C6','G6','Bb5','F6'),('v2','C5','G5','Bb4','F5'),('va','C4','G4','Bb3','F4')]:put(p,169,f'{a}:q {b}:h.');put(p,170,f'{c}:q {d}:h.')
for p,s171,s172 in [
 ('ob1','G5:h Bb5:q F5:q:ts','F5:q:te Eb5:q G4:q Eb5:q'),
 ('ob2','E5:h F5:q Bb4:q:ts','Bb4:q:te Bb4:q G4:q Bb4:q'),
 ('cl1','C5:h D5:q C5:q:ts','C5:q:te A4:q F4:q A4:q'),
 ('cl2','A4:h B4:q G4:q:ts','G4:q:te F4:q A3:q F4:q'),
 ('tr1','A5:h B5:q G5:q:ts','G5:q:te F5:q A4:q F5:q'),
 ('tr2','F5:h G5:q C5:q:ts','C5:q:te C5:q A4:q C5:q'),
 ('tr3','C5:h B4:q A4:q:ts','A4:q:te A4:q A4:q A4:q'),
 ('v1','G6:h A6:q F6:q:ts','F6:q:te Eb6:q G5:q Eb6:q'),
 ('v2','G5:h A5:q F5:q:ts','F5:q:te Eb5:q G4:q Eb5:q'),
 ('va','G4:h A4:q F4:q:ts','F4:q:te Eb4:q G3:q Eb4:q')]:put(p,171,s171);put(p,172,s172)
data['ob2'][171][1][0]['pitch']='Eb5'
for p,n169,n170,n171,n172 in [('bs1','G3','G3','Eb3','Eb3'),('tb1','C4','Bb3','G3','C4'),('tb2','G3','D3','Eb3','Eb3')]:
 put(p,169,seq(n169+':h. r:e')+tri('D4:s:st C4:s:st Bb3:s:st'));put(p,170,seq(n170+':h')+sext('Bb3:s:st A3:s:st G3:s:st A3:s:st Bb3:s:st G3:s:st')+seq('C4:e:acc F3:e:acc'));put(p,171,seq(n171+':h. r:e')+tri('D4:s:st C4:s:st Bb3:s:st'));put(p,172,n172+':w')
for p,n in [('bs2','C3'),('bt','C2')]:
 put(p,169,seq('G2:h. r:e')+tri('C3:s:st Bb2:s:st A2:s:st'));put(p,170,seq('G2:h')+sext('Bb2:s:st A2:s:st G2:s:st A2:s:st Bb2:s:st G2:s:st')+seq('C3:e:acc F2:e:acc'));put(p,171,seq('Eb2:h. r:e')+tri('D3:s:st C3:s:st Bb2:s:st'));put(p,172,n+':w')
for p in ('hn12','hn34'):
 put(p,169,seq('r:h')+tri('Bb4:e A4:e Bb4:e')+seq('E4:q'));put(p,170,seq('r:q')+tri('F4:q F4:e')+seq('C5:h'));put(p,171,'D5:h E5:q C5:q:ts');putv(p,171,2,'F4:h G4:q F4:q');put(p,172,'C5:q:te Bb4:q D4:q Bb4:q');putv(p,172,2,'D4:h '+('D4' if p=='hn12' else 'Bb3')+':q D4:q')
for p in ('xy',):put(p,169,flute_motif('G5','Eb5','C5','G4')*2);put(p,170,flute_motif('G5','D5','Bb4','G4')*2)
for p in ('hp','pf'):
 for m,ns in [(169,'G4:s:ss C5:s Eb5:s G5:s Eb5:s C5:s:se'),(170,'G4:s:ss Bb4:s D5:s G5:s D5:s Bb4:s:se'),(171,'G4:s:ss C5:s Eb5:s G5:s Eb5:s C5:s:se'),(172,'G4:s:ss Bb4:s Eb5:s G5:s Eb5:s Bb4:s:se')]:put(p,m,sext(ns)*4)
for m,n in [(169,'G1+G2'),(170,'G1+G2'),(171,'Eb1+Eb2'),(172,'C1+C2')]:put('pf',m,n+':w',2)
for p in ('vc','cb'):
 put(p,169,seq('G2:h.:ts G2:e:te')+tri('C3:s:st Bb2:s:st A2:s:st'));put(p,170,seq('G2:h')+sext('Bb2:s:st A2:s:st G2:s:st A2:s:st Bb2:s:st G2:s:st')+seq('C3:e:acc F3:e:acc'))
put('vc',171,seq('Bb2+G3:h.:ts Bb2+G3:e:te')+tri('D3:s:st C3:s:st Bb2:s:st'));words('vc',171,'div.');words('vc',171,'unis.',14);put('vc',172,'G2+C3:w');words('vc',172,'div.')
put('cb',171,seq('Eb3:h.:ts Eb3:e:te')+tri('D3:s:st C3:s:st Bb2:s:st'));put('cb',172,'C3:w')
CHECKPOINT=172

# PDF135 / printed134, mm173–188.
REVIEWED_PAGES[135]=(173,188);SYSTEMS.update({173,181});TIME_CHANGES[174]=(3,4);TEMPOS.update({173:81,179:91,186:100});KEY_CHANGES[187]=2;words('fl1',178,'rit.')
for p,n in [('v1','D6'),('v2','A5'),('va','E5')]:
 put(p,173,n+':w:ts');put(p,174,n+':q:te r:q r:q');dynamics(p,173,'fp');wedge(p,173,'crescendo',4);wedge(p,174,'stop',4)
put('pf',173,'G4+C5+E5:w:ts');put('pf',174,'G4+C5+E5:q:te r:q r:q');put('pf',173,'D4:w:ts',2);put('pf',174,'D4:q:te r:q r:q',2)
for p in ('fl1','fl2'):
 put(p,176,'G5:h.:ts');put(p,177,seq('G5:h:te')+sext('G5:s:ss A5:s Bb5:s C6:s D6:s Eb6:s:se'));put(p,178,'F6:h.')
for p,s176,s177,s178 in [
 ('ob1','D5:h.','D5:h.','G5:h.'),('ob2','Bb4:h.','A4:q:ss Bb4:q C5:q:se','Bb4:h.'),
 ('cl1','A4:h.','G4:h.','A4:h.'),('cl2','C4:h.','B3:q:ss C4:q D4:q:se','G4:q D4:h'),
 ('bs1','D3:h.','F3:h.','G3:h.'),('bs2','G2:h.','F2:h.','Eb2:h.'),
 ('tb1','C4:h.','Bb3:q C4:q D4:q','C4:h.'),('tb2','A3:h.','G3:h.','A3:h.'),
 ('bt','D3:h.','D3:h.','Bb2:h.'),('tu','G2:h.','F2:h.','Eb2:h.'),
 ('v1','G5:h.','D6:h.','G6:h.'),('v2','G4:h.','D5:h.','G5:h.'),('va','Bb3:h.','A3:q:ss Bb3:q C4:q:se','F4:q:ss C4:h:se'),
 ('vc','G2+D3:h.','F2+F3:h.','Bb2+G3:h.'),('cb','G2:h.','F2:h.','Eb3:h.')]:put(p,176,s176);put(p,177,s177);put(p,178,s178)
for p in ('hn12','hn34'):
 put(p,175,'r:q r:q A4:q');words(p,175,'a2',8);dynamics(p,175,'f',8);put(p,176,'A4+F5:q. A4+E5:e A4+D5:q');put(p,177,'A4+E5:q A4+F5:q A4+D5:q');put(p,178,'A4+D5:h.')
for p in ('tr1','tr2','tr3'):
 put(p,175,'r:q r:q E4:q');dynamics(p,175,'f',8);put(p,176,'C5:q. B4:e A4:q');put(p,177,'B4:q C5:q A4:q');put(p,178,tri('E5:e D5:e C5:e')+seq(('A4' if p=='tr3' else 'D5')+':h'))
for p in ('fl1','fl2','ob1','ob2','cl1','cl2','bs1','bs2','tb1','tb2','bt','tu','v1','v2','va','vc','cb'):dynamics(p,176,'f')
for p in ('fl1','fl2','ob1','ob2','cl1','cl2','bs1','bs2','hn12','hn34','tr1','tr2','tr3','tb1','tb2','bt','tu','v1','v2','va','vc','cb'):
 offset=4 if p.startswith('tr') else 0;dynamics(p,178,'fp',offset);wedge(p,178,'crescendo',4 if offset else 6);wedge(p,178,'stop',12);dynamics(p,178,'f',12)
put('ti',175,'G2:h.');data['ti'][175][1][0]['trill']=True;put('ti',176,'G2:q r:q r:q');put('cy',175,'u:h.:tr:ts');put('cy',176,'u:q:te r:q r:q')
for p in ('ti','cy'):dynamics(p,175,'mp');wedge(p,175,'crescendo',2);wedge(p,175,'stop',12);dynamics(p,176,'f')
put('pf',175,'r:q r:q D5:q');dynamics('pf',175,'f',8);put('pf',176,'Bb4+D5+Bb5:q. A4+D5+A5:e G4+D5+G5:q');put('pf',177,'A4+D5+A5:q Bb4+D5+Bb5:q G4+D5+G5:q');put('pf',178,tri('D5+D6:e C5+C6:e Bb4+Bb5:e')+seq('C5+C6:h'))
for m,n in [(176,'G1+G2'),(177,'F1+F2'),(178,'Eb1+Eb2')]:put('pf',m,n+':h.',2)
put('vo2',175,'r:q r:q D4:q');lyrics('vo2',175,['ぶ']);put('vo2',176,'Bb4:q. A4:e G4:q');lyrics('vo2',176,['たい','は','い']);put('vo2',177,'A4:q Bb4:q G4:q');lyrics('vo2',177,['ま','わ','た']);put('vo2',178,tri('D5:e C5:e Bb4:e')+seq('C5:h'));lyrics('vo2',178,['し','の','も','の'])
put('v1',179,'C6:h.:ts');put('v1',180,'C6:h.:te:ts');put('v1',181,'C6:h.:te');dynamics('v1',179,'p');words('v1',179,'sub.');wedge('v1',180,'diminuendo');wedge('v1',181,'stop',12)
put('v2',182,'r:q B5:h:ts');dynamics('v2',182,'mp',4)
for p,n in [('v1','A6'),('v2','B5')]:
 for m in (183,184,185):put(p,m,n+':h.:'+('ts' if m==183 and p=='v1' else 'te:ts'))
 put(p,186,n+':q:te r:q r:q');wedge(p,184,'crescendo');wedge(p,186,'stop',4)
dynamics('v1',183,'mp')
for m in (183,185):put('bells',m,'F#4:h.')
dynamics('bells',183,'mp')
for p,octv in [('va',3),('vc',2),('cb',2)]:
 ns=sext(f'F#{octv}:s G{octv}:s A{octv}:s B{octv}:s A{octv}:s G{octv}:s')
 put(p,181,seq('r:q r:q')+ns);dynamics(p,181,'mf',8);put(p,182,f'F#{octv}:h.:ts');put(p,183,seq(f'F#{octv}:h:te')+ns);put(p,184,f'F#{octv}:h.:ts');put(p,185,f'F#{octv}:h.:te:ts');put(p,186,f'F#{octv}:q:te r:q r:q');wedge(p,184,'crescendo');wedge(p,186,'stop',4)
words('vc',181,'unis.',8)
for p,n in [('va','B3'),('vc','B2')]:
 put(p,187,n+':h.:ts');put(p,188,n+':h.:te:ts')
 for m in (187,188):data[p][m][1][0]['trill']=True
 dynamics(p,187,'p');wedge(p,187,'crescendo',4)
put('ti',188,'B2:h.');data['ti'][188][1][0]['trill']=True;dynamics('ti',188,'mp');wedge('ti',188,'crescendo',4)
CHECKPOINT=188

# PDF136 / printed135, mm189–193.
REVIEWED_PAGES[136]=(189,193);SYSTEMS.add(189);REHEARSALS[189]='D'
# The new key at 187 has one sharp; the preceding flats are cancellations.
KEY_CHANGES[187]=1
for p in ('va','vc'):data[p][188][1][0].pop('tie_start',None);wedge(p,189,'stop')
wedge('ti',189,'stop')
run189='B5:t:ss F#5:t E5:t B4:t A4:e:st:se r:q A4:t:ss B4:t E5:t F#5:t A5:e:st:se'
for p in ('fl1','fl2','v1','v2'):
 for m in range(189,194):put(p,m,run189)
 dynamics(p,189,'f')
for p in ('ob1','ob2'):
 put(p,189,'B4:h.:ts');put(p,190,seq('B4:h:te')+quint('A4:s:ss B4:s C5:s D5:s E5:s:se'));put(p,191,'F#5:h.:ts');put(p,192,seq('F#5:h:te')+sext('A5:s:ss G5:s F#5:s E5:s D5:s C5:s:se'));put(p,193,'B4:h.:ts')
for p in ('cl1','cl2'):
 put(p,189,'C#4:h.:ts');put(p,190,seq('C#4:h:te')+quint('B3:s:ss C#4:s D4:s E4:s F#4:s:se'));put(p,191,'G#4:h.:ts');put(p,192,seq('G#4:h:te')+sext('B4:s:ss A4:s G#4:s F#4:s E4:s D4:s:se'));put(p,193,'C#4:h.:ts')
for p in ('ob1','ob2','cl1','cl2'):
 for m in range(189,194):data[p][m][1][0]['trill']=True
 for m in (189,193):wedge(p,m,'crescendo')
 wedge(p,190,'stop');dynamics(p,190,'f');wedge(p,190,'diminuendo',1);wedge(p,190,'stop',6);wedge(p,190,'crescendo',8);wedge(p,192,'stop');wedge(p,192,'diminuendo');wedge(p,192,'stop',6);wedge(p,192,'crescendo',8);wedge(p,192,'stop',12)
for p,pickup,first,second,third,fourth in [('bs1','B1','F#2','E2','G2','A2'),('bs2','B1','F#2','E2','G2','A2'),('bt','B1','F#2','E2','G2','A2'),('tb1','B2','F#3','E3','G3','A3'),('tb2','B2','F#3','E3','G3','A3'),('hn12','F#3','C#4','B3','D4','E4'),('hn34','F#3','C#4','B3','D4','E4')]:
 put(p,190,f'r:q r:q {pickup}:q');dynamics(p,190,'f',8);put(p,191,f'{first}:q {second}:q {second}:e {first}:e');put(p,192,f'{third}:q {fourth}:h:ts');put(p,193,f'{fourth}:h:te r:q')
for p in ('hn12','hn34'):words(p,190,'a2',8)
for m in range(189,194):
 n='B1' if m<193 else 'C2';put('tu',m,f'{n}:e:acc:st {n}:e:acc:st r:q r:q')
 n='B2' if m<193 else 'C3';put('ti',m,f'{n}:e {n}:e r:q r:q')
for p in ('tu','ti'):dynamics(p,189,'f')
for m,n in [(190,'F#4'),(191,'A4'),(192,'F#4')]:put('bells',m,n+':h.')
dynamics('bells',190,'f');put('xy',189,'u:h.');clef('xy',189,'percussion');TRANSPOSE_CHANGES['xy',189]=(0,0,0);PERCUSSION_MIDI_CHANGES['xy',189]=52;words('xy',189,'T-tam');dynamics('xy',189,'f')
for p in ('hp','pf'):
 for m in (189,191,193):put(p,m,'r:e B3:e:ss F#4:e B3:e E4:e B3:e'+(':se' if m==193 else ''))
 for m in (190,192):put(p,m,'A4:e B3:e E4:e B3:e F#4:e B3:e:se')
 dynamics(p,189,'f')
for m in range(189,193):put('hp',m,'B2:h.:'+('ts' if m==189 else 'te' if m==192 else 'te:ts'),2);put('pf',m,'B0+B1:h.',2)
put('hp',193,'C3:h.:ts',2);put('pf',193,'C1+C2:h.',2)
for p,low,hi,mid,top in [('va','B3','F#4','E4','A4'),('vc','B2','F#3','E3','A3')]:
 for m in (189,191,193):put(p,m,f'{low}:e {low}:e {hi}:e {low}:e {mid}:e {low}:e')
 for m in (190,192):put(p,m,f'{top}:e {low}:e {mid}:e {low}:e {hi}:e {low}:e')
 dynamics(p,189,'f');words(p,189,'stacc.')
for m in range(189,193):put('cb',m,'B2:h.:'+('ts' if m==189 else 'te' if m==192 else 'te:ts'))
put('cb',193,'C3:h.:ts');dynamics('cb',189,'f')
CHECKPOINT=193

# PDF137 / printed136, mm194–199.
REVIEWED_PAGES[137]=(194,199);SYSTEMS.add(194);TIME_CHANGES.update({197:(5,4),198:(3,4)});TEMPOS[197]=128
for p in ('fl1','fl2','v1','v2'):
 for m in (194,195,196):put(p,m,run189)
for p in ('ob1','ob2'):
 put(p,194,seq('B4:h:te')+quint('A4:s:ss B4:s C5:s D5:s E5:s:se'));put(p,195,'F#5:h.:ts');put(p,196,'F#5:h.:te')
for p in ('cl1','cl2'):
 put(p,194,seq('C#4:h:te')+quint('B3:s:ss C#4:s D4:s E4:s F#4:s:se'));put(p,195,'G#4:h.:ts');put(p,196,'G#4:h.:te')
for p in ('ob1','ob2','cl1','cl2'):
 for m in (194,195,196):data[p][m][1][0]['trill']=True
 wedge(p,194,'stop');dynamics(p,194,'f');wedge(p,194,'diminuendo',1);wedge(p,194,'stop',6);wedge(p,194,'crescendo',8);wedge(p,195,'stop');wedge(p,195,'diminuendo',8);wedge(p,196,'stop');wedge(p,196,'crescendo');wedge(p,197,'stop')
for p,a,b,c,d,last in [('bs1','B2','A2','E2','D3','A3'),('bs2','B2','A2','E2','D3','B2'),('bt','B2','A2','E2','D3','B2'),('tb1','B3','A3','E3','D4','B3'),('tb2','B3','A3','E3','D4','B3'),('hn12','F#4','E4','C#4','A4','F#4+B4'),('hn34','F#4','E4','C#4','A4','F#4+B4')]:
 put(p,194,f'{a}:q {b}:q. {c}:e');put(p,195,f'{a}:q {b}:q {d}:q');put(p,196,last+':h.');dynamics(p,196,'sfz');wedge(p,196,'crescendo');wedge(p,197,'stop')
for m in (194,195,196):
 put('tu',m,'C2:e:acc:st C2:e:acc:st r:q r:q');put('ti',m,'C3:e C3:e r:q r:q')
for m,n in [(194,'B4'),(195,'A4'),(196,'E5')]:put('bells',m,n+':h.')
put('bells',197,'D5:h. r:h');put('ti',197,'r:h C#3:h.');data['ti'][197][1][1]['trill']=True;dynamics('ti',197,'mp',8);wedge('ti',197,'crescendo',8);wedge('ti',198,'stop')
for p in ('hp','pf'):
 for m in (194,196):put(p,m,'A4:e:ss B3:e E4:e B3:e F#4:e B3:e:se')
 put(p,195,'r:e B3:e:ss F#4:e B3:e E4:e B3:e')
put('hp',194,'C3:h.:te',2);put('hp',195,'C3:h.:ts',2);put('hp',196,'C3:h.:te',2)
for m in (194,195,196):put('pf',m,'C1+C2:h.',2)
for p,low,hi,mid,top in [('va','B3','F#4','E4','A4'),('vc','B2','F#3','E3','A3')]:
 for m in (194,196):put(p,m,f'{top}:e {low}:e {mid}:e {low}:e {hi}:e {low}:e')
 put(p,195,f'{low}:e {low}:e {hi}:e {low}:e {mid}:e {low}:e')
for m in (194,195,196):put('cb',m,'C3:h.:'+('te' if m==196 else 'te:ts'))
put('v1',197,seq('r:w')+sext('A5:s:ss B5:s C6:s D6:s E6:s F#6:s:se'));put('v2',197,seq('r:w')+sext('A4:s:ss B4:s C5:s D5:s E5:s F#5:s:se'))
for p in ('v1','v2'):dynamics(p,197,'mf',16);wedge(p,197,'crescendo',16);wedge(p,198,'stop')
for p,a,b in [('fl1','G6','E6'),('fl2','G6','E6'),('ob1','G5','E5'),('ob2','E5','A4'),('cl1','D#5','D5'),('cl2','F#4','F#4'),('bs1','A#3','A3'),('bs2','C#3','F2'),('hn12','B4+D5','G4+B4'),('hn34','G#4+D5','E4+B4'),('tr1','A5','F#5'),('tr2','D#5','D5'),('tr3','B#4','B4'),('tb1','A#3','A3'),('tb2','E3','E3'),('bt','C#3','F2'),('tu','C#2','F1'),('ti','C#3','F2'),('v1','G6','E6'),('v2','B#4+G5','C5+E5'),('va','E4+A#4','E4+A4'),('vc','C#3+A#3','F2+A3'),('cb','C#3','F2')]:
 put(p,198,a+':q:acc:ten r:q r:q');put(p,199,b+':q:acc:ten r:q r:q');dynamics(p,198,'f')
for p in ('v2','va','vc'):words(p,198,'div.')
put('pf',198,'G5+A#5+C#6+G6:q r:q r:q');put('pf',199,'E5+A5+C6+E6:q r:q r:q');put('pf',198,'C#2+C#3:q r:q r:q',2);put('pf',199,'F1+F2:q r:q r:q',2);dynamics('pf',198,'f')
CHECKPOINT=199

# PDF138 / printed137, mm200–219.
REVIEWED_PAGES[138]=(200,219);SYSTEMS.update({200,209});TIME_CHANGES.update({200:(4,4),201:(3,4)});TEMPOS.update({201:118,205:108,207:91,209:107,217:67});REHEARSALS[205]='E';words('fl1',204,'rit.');words('v1',217,'Silent.')
for p,n in [('fl1','F#6'),('fl2','F#6'),('ob1','F#5'),('ob2','A4'),('cl1','C#5'),('cl2','E#4'),('bs1','A3'),('bs2','B2'),('hn12','A#4+C#5'),('hn34','E4+C#5'),('tr1','G5'),('tr2','E#5'),('tr3','B4'),('tb1','A3'),('tb2','D#3'),('bt','F2'),('tu','B1'),('ti','B2'),('va','D#4+F#4'),('vc','B2+F#3'),('cb','B2')]:put(p,200,n+':q:acc:ten r:q r:h')
put('bd',200,'u:q r:q r:h');put('pf',200,'F#5+B5+D#6+F#6:q r:q r:h');put('pf',200,'B0+B1:q r:q r:h',2)
put('v1',200,'F#6:q:acc:ten r:q B5:h:ts');put('v1',201,'B5:h.:te');put('v2',200,'B4+F#5:q:acc:ten r:q B4:h:ts');put('v2',201,'B4:h.:te');words('v2',200,'unis.',8)
for p,n in [('v1','B5'),('v2','B4')]:
 dynamics(p,200,'fp',8);put(p,202,n+':h.:tr:ts');put(p,203,n+':h.:tr:te:ts');wedge(p,202,'crescendo');wedge(p,204,'stop',4)
for p,a,b,c in [('fl1','B5','C#6','D#6'),('fl2','B5','C#6','D#6'),('ob1','B4','C#5','D#5'),('ob2','B4','C#5','D#5'),('cl1','C#5','D#5','E#5'),('cl2','C#4','D#4','E#4'),('tr1','C#5','D#5','E#5'),('tr2','C#5','D#5','E#5'),('tr3','C#5','D#5','E#5'),('v1','B5','C#6','D#6'),('v2','B4','C#5','D#5')]:
 first=seq(a+':q:tr:te') if p in ('v1','v2') else seq('r:q');put(p,204,first+tri(f'{a}:q:acc {b}:q:acc {c}:q:acc'));dynamics(p,204,'f',4)
put('ti',204,'B2:h.');data['ti'][204][1][0]['trill']=True;wedge('ti',204,'crescendo');wedge('ti',205,'stop');put('ti',205,'E3:q r:q r:q');dynamics('ti',205,'f')
put('cy',204,'u:h.:tr:ts');put('cy',205,'u:q:te r:q r:q');dynamics('cy',204,'mp');wedge('cy',204,'crescendo');wedge('cy',205,'stop');dynamics('cy',205,'f');put('bd',205,'u:q r:q r:q');dynamics('bd',205,'f')
put('hp',204,seq('B2:e')+[{'forward':True,'dur':10}],2);words('hp',204,'gliss. ad lib. ↑↓↑');dynamics('hp',204,'mp');wedge('hp',204,'crescendo');wedge('hp',205,'stop');dynamics('hp',205,'f')
for p in ('fl1','fl2'):
 for m in (205,206,207,208):put(p,m,'E6:h.:'+('ts' if m in (205,207) else 'te'))
 for m in (205,206):data[p][m][1][0]['trill']=True
for p,a,b,c,end in [('ob1','G5','F#5','E5','A5'),('ob2','E5','B4','B4','D5'),('cl1','A4','G#4','F#4','B4'),('cl2','F#4','C#4','C#4','F#4'),('hn12','D5','C#5','B4','G4+E5'),('hn34','D5','C#5','B4','G4+E5'),('tr3','A4','G#4','F#4','B4')]:
 put(p,205,f'{a}:q. {b}:e {c}:q');put(p,206,f'{b}:q {a}:q {c}:q');put(p,207,end+':h.:ts');put(p,208,end+':h.:te')
for p in ('hn12','hn34'):words(p,205,'a2');dynamics(p,205,'f')
for p,a,b in [('bs1','F#3','F#3'),('bs2','E2','E2'),('tr1','F#5','F#5'),('tr2','C#5','D5'),('tb1','F#3','F#3'),('tb2','B2','C3'),('bt','E2','E2'),('tu','E1','E1'),('v1','E6','E6'),('v2','E5','E5'),('va','G3+B3','A3+E4'),('vc','E2+B2','E2+C3'),('cb','E2','E2')]:
 put(p,205,a+':h.:ts');put(p,206,a+':h.:te');put(p,207,b+':h.:ts');put(p,208,b+':h.:te')
for p in ('tb1','tb2','bt','tu','va','vc','cb'):dynamics(p,205,'f')
for p in ('v1','v2','va','vc','cb'):wedge(p,206,'diminuendo',8);wedge(p,207,'stop')
for p in ('fl1','fl2','ob1','ob2','cl1','cl2','bs1','bs2','hn12','hn34','tr1','tr2','tr3','tb1','tb2','bt','tu','v1','v2','va','vc','cb'):
 dynamics(p,207,'fp');wedge(p,207,'crescendo');wedge(p,208,'stop',12);dynamics(p,208,'f',12)
for m in (205,206,207):put('bells',m,'E4:h.')
dynamics('bells',205,'f')
for m in (207,208):put('ti',m,'E3:h.');data['ti'][m][1][0]['trill']=True
dynamics('ti',207,'fp');wedge('ti',207,'crescendo');wedge('ti',208,'stop',12);dynamics('ti',208,'f',12)
put('cy',208,'u:h.:tr');dynamics('cy',208,'mp');wedge('cy',208,'crescendo');wedge('cy',208,'stop',12);dynamics('cy',208,'f',12)
put('pf',205,'G4+B4+G5:q. F#4+F#5:e E4+E5:q');put('pf',206,'F#4+F#5:q G4+G5:q E4+E5:q');put('pf',205,'E1+E2:h.:ts',2);put('pf',206,'E1+E2:h.:te',2);dynamics('pf',205,'f')
put('pf',207,seq('A4+C5+A5:h')+trem_pair('C5+A5','A4','q'));put('pf',207,seq('E1+E2:h')+trem_pair('E1','E2','q'),2);put('pf',208,trem_pair('C5+A5','A4','h.'));put('pf',208,trem_pair('E1','E2','h.'),2);dynamics('pf',207,'fp');wedge('pf',207,'crescendo');wedge('pf',208,'stop',12);dynamics('pf',208,'f',12)
for m in (209,210,211):put('v1',m,'E6:h.:'+('ts' if m==209 else 'te' if m==211 else 'te:ts'))
put('v1',213,'A5:h.')
for m in (214,215,216):put('v1',m,'D6:h.:'+('ts' if m==214 else 'te' if m==216 else 'te:ts'))
for m,n in [(209,'A5'),(210,'B5'),(211,'G5')]:put('v2',m,n+':h.')
for m in range(212,217):put('v2',m,'F#5:h.:'+('ts' if m==212 else 'te' if m==216 else 'te:ts'))
for p in ('v1','v2'):words(p,209,'sub.');dynamics(p,209,'p');wedge(p,215,'diminuendo');wedge(p,217,'stop')
CHECKPOINT=219

# PDF139 / printed138, mm220–238.
REVIEWED_PAGES[139]=(220,238);SYSTEMS.update({220,231});TEMPOS[220]=167;words('fl1',220,'4th Star');REHEARSALS.update({222:'A',235:'B'})
for p,n in [('v1','A6'),('v2','A5'),('va','B4+E5')]:
 put(p,222,n+':h.:ts');put(p,223,n+':h.:te');put(p,224,n+':h.:tr:ts');put(p,225,n+':h.:tr:te:ts');put(p,226,n+':q:tr:te r:q r:q');dynamics(p,222,'sfp');wedge(p,224,'crescendo');wedge(p,226,'stop',4)
phrase227=seq('B4:s:ss C5:s D5:s E5:s D5:s C5:s B4:s A4:s B4:q:se:ts')
phrase228=seq('E5:s:ss F#5:s G5:s A5:s:se G5:s:ss F#5:s E5:s D5:s:se E5:q:ts')
TRANSPOSE_CHANGES['fl2',227]=(0,0,0);words('fl2',227,'Fl.')
for p in ('fl2','v2'):
 put(p,227,phrase227);put(p,228,'B4:h.:te:ts' if p=='v2' else 'B4:h.:te');dynamics(p,227,'f')
for p in ('fl1','v1'):
 put(p,228,phrase228);dynamics(p,228,'f')
data['fl1'][228][1][-1].pop('tie_start',None)
for p in ('fl1','fl2'):put(p,229,'r:e B4:e:ss E5:e F#5:e:se F#5:e:ss B5:e:se')
put('v1',229,'E5:e:te B4:e E5:e F#5:e F#5:e B5:e');put('v2',229,'B4:e:te B4:e E5:e F#5:e F#5:e B5:e')
for p in ('fl1','fl2','v1'):put(p,230,'A5:q E5:q A5:q')
put('v2',230,'A5:q E5:q A4:q')
for p in ('hn12','hn34'):
 for m in (228,229,230):put(p,m,'B4:h.:'+('ts' if m==228 else 'te' if m==230 else 'te:ts'))
 words(p,228,'a2');dynamics(p,228,'sfz');dynamics(p,228,'mp',1);wedge(p,228,'crescendo',2);wedge(p,231,'stop')
put('pf',227,'E4+B4:q E4:e B4:q.');dynamics('pf',227,'f')
for m in (228,229,230):put('pf',m,'E4+B4:q E4:e B4:e E4:q')
for m,n in [(227,'B1+B2'),(228,'A1+A2'),(229,'G1+G2'),(230,'F#1+F#2')]:put('pf',m,n+':h.',2)
words('gt',227,'Dist.');dynamics('gt',227,'f');SOUND_PROGRAM_CHANGES['gt',227]=31
put('gt',227,'F#3+B3:q:ten B3:e:st B3:e:st B3:e:st B3:e:st')
for m,n in [(228,'A3'),(229,'G3')]:put('gt',m,' '.join([n+':e:st']*6))
put('gt',230,'F#3:e:st F#3:e:st F#3:e:st F#3:e:st F#3:q');data['gt'][230][1][-1]['notehead']='x';words('gt',230,'slide ↑',8)
for m,ns in [(227,'E4:q D4:q E4:q'),(228,'D4:q E4:q D4:q'),(229,'E4:q D4:q E4:q'),(230,'D4:q E4:q D4:q')]:
 put('va',m,ns)
 for e in data['va'][m][1]:e['trem']=2
words('va',227,'unis.');dynamics('va',227,'f');words('vc',227,'unis.');dynamics('vc',227,'f')
for m,n in [(227,'B2'),(228,'E3'),(229,'G3'),(230,'F#3')]:put('vc',m,n+':h.')
for p in ('fl2','v2'):put(p,231,phrase227);put(p,232,'B4:h.:te:ts' if p=='v2' else 'B4:h.:te')
for p in ('fl1','v1'):put(p,232,phrase228)
data['fl1'][232][1][-1].pop('tie_start',None)
for p in ('fl1','fl2'):put(p,233,'r:e B4:e:ss E5:e F#5:e:se F#5:e:ss B5:e:se')
put('v1',233,'E5:e:te B4:e E5:e F#5:e F#5:e B5:e');put('v2',233,'B4:e:te B4:e E5:e F#5:e F#5:e B5:e')
put('fl1',234,'A5:q r:h');put('fl2',234,'A5:q E5:h');put('v1',234,'A5:q E6:h');put('v2',234,'A5:q E5:h')
for p,n in [('hn12','A4+B4'),('hn34','E4+B4')]:
 put(p,231,f'{n}:s:st {n}:s:st {n}:e:st r:e {n}:s:st {n}:s:st {n}:q:st');dynamics(p,231,'f')
for p,n in [('tr1','F#5'),('tr2','C#5'),('tr3','B4')]:
 put(p,232,n+':h.:ts');put(p,233,n+':h.:te');put(p,234,' '.join([n+':s:st']*4)+f' {n}:q:st r:q');dynamics(p,232,'sfz');dynamics(p,232,'mp',1);wedge(p,232,'crescendo',2);wedge(p,234,'stop');dynamics(p,234,'f')
for m,n in [(231,'E2+E3'),(232,'D2+D3'),(233,'C2+C3'),(234,'B1+B2')]:put('pf',m,'B4+E5:q B4:e E5:e B4:q');put('pf',m,n+':h.',2)
put('gt',231,'B3+E4:q E4:e:st E4:e:st E4:e:st E4:e:st')
for m,n in [(232,'D4'),(233,'C4')]:put('gt',m,' '.join([n+':e:st']*6))
put('gt',234,'B3:e:st B3:e:st B3:e:st B3:e:st B3:q');data['gt'][234][1][-1]['notehead']='x';words('gt',234,'slide ↑',8)
for m,ns in [(231,'E4:q D4:q E4:q'),(232,'D4:q E4:q D4:q'),(233,'E4:q D4:q A4:q'),(234,'D4:q E4:q D4:q')]:
 put('va',m,ns)
 for e in data['va'][m][1]:e['trem']=2
put('vc',231,'A3:h.');put('vc',232,'G3:h.:ts');put('vc',233,'G3:q:te F#3:q:ss E3:q:se');put('vc',234,'E3:q:ss B2:h:se')
for p,a,b,c,d,e,f,g in [('ob1','E5','B5','E5','A5','F#5','G5','A4'),('ob2','E5','B5','E5','A5','F#5','G5','A4'),('cl1','F#4','C#5','F#4','B4','G#4','A4','B3'),('cl2','F#4','C#5','F#4','B4','G#4','A4','B3'),('hn12','B4','F#5','B4','E5','C#5','D5','E4'),('hn34','B4','F#5','B4','E5','C#5','D5','E4')]:
 put(p,235,a+':h.');put(p,236,f'{b}:q:ss {c}:q {b}:q:se');put(p,237,f'{d}:h {e}:e:ss {f}:e:se');middle={'ob1':'D5','ob2':'D5','cl1':'E4','cl2':'E4','hn12':'A4','hn34':'A4'}[p];put(p,238,f'{e}:q:ss {middle}:q {g}:q:se');dynamics(p,235,'f')
for p in ('hn12','hn34'):words(p,235,'a2')
for p in ('bs1','bs2','bt'):
 put(p,235,'C#2:q:ss A2:q E3:q');dynamics(p,235,'f');put(p,236,'A3:h.');put(p,237,('G3' if p=='bs1' else 'D3')+':h.');put(p,238,('F#3' if p=='bs1' else 'D2')+':h.:se')
put('tb1',235,'E4:h.:ts');put('tb1',236,'E4:h.:te');put('tb1',237,'A3:h.');put('tb1',238,'A3:h.');put('tb2',235,'A3:h.');put('tb2',236,'C#4:h.');put('tb2',237,'G3:h.');put('tb2',238,'F#3:h.')
for p in ('tb1','tb2'):dynamics(p,235,'f')
put('pf',235,'B4+E5:q E5:s:ss B5:s A5:s E5:s:se B4:s:ss A4:s E4:s C#4:s:ts');put('pf',236,'C#4:q:te:se A5+A6:q E5+A5+E6:q');put('pf',237,'E5+A5+E6:e D6:q D5+A5:e:ts D5+A5:q:te');put('pf',238,'A5+D6+E6+A6:h.');data['pf'][238][1][0]['arpeggiate']=True
for m,n in [(235,'C#2+C#3'),(236,'C#2+C#3'),(237,'D2+D3'),(238,'D2+D3')]:put('pf',m,n+':h.:'+('ts' if m in (235,237) else 'te'),2)
put('gt',235,'A3+C#4:q:ten C#4:e:st C#4:e:st C#4:e:st C#4:e:st');put('gt',236,'C#4:e:st C#5:e:ten C#4:e:st C#4:e:st A4:e:ten C#4:e:st');put('gt',237,'A4+D5:q:ten D4:e:st D4:e:st D4:e:st D4:e:st');put('gt',238,'D4:e:st D4:e:st D5:h')
put('v1',235,'E6:h.');put('v1',236,'B5:q:ss E5:q B5:q:se');put('v1',237,'A5:h F#5:e:ss G5:e:se');put('v1',238,'F#5:q:ss D5:q A4:q:se')
put('v2',235,'E5:h.');put('v2',236,'B4:q:ss E4:q B4:q:se');put('v2',237,'A4:h A4:e:ss B4:e:se');put('v2',238,'A4:q:ss F#4:q:se F#4:q')
put('va',235,'C#4:h.:ts');put('va',236,'C#4:h.:te');put('va',237,'E4:h D4:q:ts');put('va',238,'D4:q:te A3:q:ss D4:q:se')
put('vc',235,'C#2:q:ss A2:q:se E3:q:ts');put('vc',236,'E3:q:te A3:q:ss E3:q:se');put('vc',237,'D3+G3:h.');put('vc',238,'D2+F#3:h.');words('vc',237,'div.')
CHECKPOINT=238

if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 save_score(OUT/'05_utsukushiki-hito_录入中.musicxml')
