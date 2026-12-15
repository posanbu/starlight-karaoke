"""Manual visual transcription of song 04, source PDF83 onward."""
from pathlib import Path
exec((Path(__file__).parent/'musicxml_core.py').read_text())
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'中间产物'/'重建输出'
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True)
TITLE='ペン：力：刀'
CREATORS=[('lyricist','Kanata NAKAMURA'),('composer','Junichi SATO'),('arranger','Tatsuya YANO, Kotaro KOTAKA'),('arranger','Orchestrated by Ryunosuke KASAI')]
N=247;CHECKPOINT=247;BASE_KEY=-4
DESCRIPTION='Full-length manual visual transcription, measures 1–247, source PDF83–110. Printed p102 (PDF103), measures 179–185, completed and proofread from replacement p102.heic on 2026-12-02. Full-score visual reproof completed on 2026-12-02; detailed corrections recorded in 第四首复核记录.json. Native playback and layout are not certified by this visual pass.'
PARTS=[
('fl','Flute 1,2','Fl.1,2',['G2'],-4,74,None),('ob','Oboe 1,2','Ob.1,2',['G2'],-4,69,None),('cl','Clarinet 1,2 in B♭','Cl.1,2',['G2'],-2,72,(-1,-2,0)),('bs','Bassoon 1,2','Bsn.1,2',['F4'],-4,71,None),
('hn12','Horn 1,2 in F','Hrn.1,2',['G2'],-3,61,(-4,-7,0)),('hn34','Horn 3,4 in F','Hrn.3,4',['G2'],-3,61,(-4,-7,0)),('tr1','Trumpet 1 in B♭','Trp.1',['G2'],-2,57,(-1,-2,0)),('tr23','Trumpet 2,3 in B♭','Trp.2,3',['G2'],-2,57,(-1,-2,0)),('tb','Trombone 1,2','Trb.1,2',['F4'],-4,58,None),('bt','Bass Trombone','B.Trb.',['F4'],-4,58,None),('tu','Tuba','Tub.',['F4'],-4,59,None),
('ti','Timpani','Timp.',['F4'],0,48,None),('bd','Bass Drum','B.D.',['percussion'],None,117,None),('cy','Crash Cymbals','C.Cyms.',['percussion'],None,120,None),('bells','Tubular Bells','T.Bells',['G2'],-4,15,None),('glock','Glockenspiel','Glock.',['G2'],-4,10,(0,0,2)),('hp','Harp','Hp.',['G2','F4'],-4,47,None),('pf','Piano','Pf.',['G2','F4'],-4,1,None),('gt','Electric Guitar','E.Gt.',['G2'],-4,30,(0,0,-1)),
('vo1','Vocal 1（星見純那）','Vo.1',['G2'],-4,54,None),('vo2','Vocal 2（大場なな）','Vo.2',['G2'],-4,54,None),('v1','Violin I','Vln.I',['G2'],-4,49,None),('v2','Violin II','Vln.II',['G2'],-4,49,None),('va','Viola','Vla.',['C3'],-4,49,None),('vc','Violoncello','Vc.',['F4'],-4,49,None),('cb','Contrabass','Cb.',['F4'],-4,49,(0,0,-1))]
GROUP_START={0:('Woodwinds',1),4:('Brass',2),11:('Percussion',3),19:('Vocals',4),21:('Strings',5)}
GROUP_END={3:1,10:2,15:3,20:4,25:5};PERCUSSION_MIDI={'bd':36,'cy':50}
TIME_CHANGES={1:(4,4)};KEY_CHANGES={1:-4};TEMPOS={1:80};REHEARSALS={1:'A'};SYSTEMS={1}
data={p[0]:{m:{st:[] for st in range(1,len(p[3])+1)} for m in range(1,N+1)} for p in PARTS}
# PDF83, first five bars.
for m in (1,5):putv('ob',m,1,'C5:s:ss Bb4:s:se Bb4:s:ss Ab4:s:se G4:q E4:s:ss F4:e.:ts F4:q:te:se')
putv('ob',2,1,'G4:s:ss F4:s G4:e:se Ab4:q Ab4:e. Ab4:s:ss Bb4:s Ab4:s:se C5:s:ss Bb4:s:se')
putv('ob',3,1,'Bb4:s:ss Ab4:s:se Ab4:s:ss Bb4:s:se Ab4:s:ss G4:e.:se G4:e:gr:ss F4:q:se G4:e:gr:ss F4:q:se')
putv('ob',4,1,'G4:e:ss Ab4:e:se Bb4:q Ab4:e. C5:s Bb4:e D5:e:gr:ss C5:e:se')
for m in range(1,6):putv('ob',m,2,'C4:w'+(':te' if m%2==0 else ':ts'))
dynamics('ob',1,'f')
putv('cl',5,1,'D5:s:ss C5:s:se C5:s:ss Bb4:s:se A4:q F#4:s:ss G4:e.:ts G4:q:te:se');putv('cl',5,2,'D4:w:ts');dynamics('cl',5,'f')
for m in (1,3,5):
 for p,n in [('ti','C3'),('bd','u'),('bells','C5')]:put(p,m,f'{n}:q r:q r:h')
for p in ('ti','bd','bells'):dynamics(p,1,'mf')
for m in range(1,6):
 put('hp',m,'C4:e G3:e C4:e G4:e F#4:e E4:e D4:e E4:e')
 for p in ('hp','pf'):put(p,m,'C2+C3:w'+(':te' if m%2==0 else ':ts'),2)
for p in ('hp','pf'):dynamics(p,1,'mf')
for p,n in [('v1','G4'),('v2','C4'),('va','F3'),('vc','C3'),('cb','C3')]:
 for m in range(1,6):put(p,m,n+':w:tr:ts'+(':te' if m>1 else ''))
 dynamics(p,1,'mf')
# ---- 原录入段：04_extend_15.py ----
# PDF84, m6–15.
SYSTEMS.update((6,11));TEMPOS[9]=94;REHEARSALS[13]='B';words('fl',7,'accel.');words('v1',7,'accel.')
def pen_shift(es,table):
 out=copy.deepcopy(es)
 for e in out:
  if 'pitch' in e and e['pitch'] not in ('r','u'):e['pitch']='+'.join(table.get(n,n) for n in e['pitch'].split('+'))
 return out
pen_to_cl={'C4':'D4','C5':'D5','Bb4':'C5','Ab4':'Bb4','G4':'A4','E4':'F#4','F4':'G4','D5':'E5'}
pen_up={'C4':'C5','C5':'C6','Bb4':'Bb5','Ab4':'Ab5','G4':'G5','E4':'E5','F4':'F5','D5':'D6'}
for m,src in [(6,2),(7,3),(8,4),(9,1),(10,2),(11,3),(12,4)]:
 putv('ob',m,1,EXTRA_VOICES['ob',src,1,1]);putv('ob',m,2,'C4:w'+(':te' if m%2==0 else ':ts'))
 putv('cl',m,1,pen_shift(EXTRA_VOICES['ob',src,1,1],pen_to_cl));putv('cl',m,2,'D4:w'+(':te' if m%2==0 else ':ts'))
for m,src in [(9,1),(10,2),(11,3),(12,4)]:
 putv('fl',m,1,pen_shift(EXTRA_VOICES['ob',src,1,1],pen_up));putv('fl',m,2,'C5:w'+(':te' if m%2==0 else ':ts'))
for p in ('fl','ob','cl'):dynamics(p,9,'f')
wood13='Ab5:s:ss F5:s:se G5:s:ss Bb5:s:se G5:q G5:e Ab5:s:ss Bb5:s:se C6:e Db6:e'
wood14='Db6:s:ss C6:s:se C6:s:ss Bb5:s:se Bb5:e G5:e F5:s:ss Ab5:s:se C6:s:ss Bb5:s:se Ab5:s:ss G5:s:se G5:s:ss F5:s:se'
wood15='F5:s:ss E5:s:se F5:e G5:e Ab5:e Bb5:e Ab5:s:ss G5:s:se Ab5:e G5:e'
table={'Ab5':'Bb5','F5':'G5','G5':'A5','Bb5':'C6','C6':'D6','Db6':'Eb6','E5':'F#5'}
for p in ('fl','ob','cl'):
 for m,s in [(13,wood13),(14,wood14),(15,wood15)]:put(p,m,pen_shift(seq(s),table) if p=='cl' else s)
 dynamics(p,13,'f');words(p,13,'a2')
for m in (7,9,11,13,15):
 for p,n in [('ti','C3'),('bd','u'),('bells','C5')]:put(p,m,f'{n}:q r:q r:h')
put('ti',13,'C3:s:gr C3:s:gr C3:q r:q r:h');put('cy',13,'u:w:ls')
for p in ('ti','bd','cy','bells'):dynamics(p,13,'f')
for m in range(6,16):
 put('hp',m,'C4:e G3:e C4:e G4:e F#4:e E4:e D4:e E4:e')
 put('hp',m,'C2+C3:w'+('' if m>=13 else ':te' if m%2==0 else ':ts'),2)
 put('pf',m,'C2+C3:w'+(':te' if m%2==0 else ':ts'),2)
dynamics('hp',13,'f')
for p,n in [('v1','G4'),('v2','C4'),('va','F3'),('vc','C3'),('cb','C3')]:
 for m in range(6,16):put(p,m,n+':w:tr:ts:te')
 wedge(p,11,'crescendo');wedge(p,13,'stop');dynamics(p,13,'f')
# ---- 结束：04_extend_15.py ----

# ---- 原录入段：04_extend_20.py ----
# PDF85 m16–20.
SYSTEMS.add(16)
wood16='F5:e E5:s:ss F5:s:se Ab5:e G5:e F5:s:ss E5:s:se Ab5:s:ss Bb5:s:se Bb5:s:ss Ab5:s:se Bb5:s:ss G5:s:se'
for p in ('fl','ob','cl'):
 put(p,16,pen_shift(seq(wood16),table) if p=='cl' else wood16)
 for m,src in [(17,13),(18,14),(19,15),(20,16)]:put(p,m,[e for e in data[p][src][1] if 'direction' not in e])
for m in range(17,21):
 es=copy.deepcopy(data['cl'][m][1])
 for e in es:
  if e.get('pitch') and e['pitch']!='r':e['pitch']=e['pitch'][:-1]+str(int(e['pitch'][-1])-1)
 put('tr23',m,es)
words('tr23',17,'3. con sordino');dynamics('tr23',17,'f')
# Only trumpet 3 is muted; do not change the program for the combined 2/3 staff.
for m in (17,19):
 for p,n in [('bd','u'),('bells','C5')]:put(p,m,f'{n}:q r:q r:h')
put('ti',17,'C3:s:gr C3:s:gr C3:q r:q r:h');put('ti',19,'C3:q r:q r:h');put('cy',17,'u:w:ls');dynamics('cy',17,'f')
for m in range(16,21):
 put('hp',m,'C4:e G3:e C4:e G4:e F#4:e E4:e D4:e E4:e');put('hp',m,'C2+C3:w',2);put('pf',m,'C2+C3:w'+(':te' if m%2==0 else ':ts'),2)
for p,n in [('v1','G4'),('v2','C4'),('va','F3'),('vc','C3'),('cb','C3')]:
 put(p,16,n+':w:tr:te')
 if p=='va':n='G3'
 for m in range(17,21):put(p,m,' '.join([n+':e:st']*8))
# ---- 结束：04_extend_20.py ----

# ---- 原录入段：04_extend_24.py ----
# PDF86 m21–24.
SYSTEMS.add(21)
for p in ('fl','ob','cl'):
 for m,src in [(21,13),(22,14),(23,15)]:put(p,m,[e for e in data[p][src][1] if 'direction' not in e])
 s='F5:e E5:s:ss F5:s:se Ab5:e G5:e r:h';put(p,24,pen_shift(seq(s),table) if p=='cl' else s)
for m,src in [(21,17),(22,18),(23,19)]:put('tr23',m,[e for e in data['tr23'][src][1] if 'direction' not in e])
put('tr23',24,'G4:e F#4:s:ss G4:s:se Bb4:e A4:e r:h')
for p,ns in [('bs',['Ab2+Eb3','F2+C3','C2+G2']),('tb',['Ab3','F3','C3+G3']),('bt',['Ab2','F2','G2']),('tu',['Ab1','F1','C2'])]:
 for m,n in zip((21,22,23),ns):put(p,m,n+':w')
 put(p,24,ns[-1]+':h r:h');dynamics(p,21,'f');dynamics(p,24,'sfp');wedge(p,24,'crescendo');wedge(p,24,'stop',8);dynamics(p,24,'f',8)
words('tb',21,'a2')
put('ti',21,'C3:s:gr C3:s:gr C3:q r:q r:h');put('ti',22,'F2:q r:q F2:h:tr');dynamics('ti',22,'mf',8);wedge('ti',22,'crescendo',8)
put('ti',23,'C3:q r:q r:h');dynamics('ti',23,'f');wedge('ti',23,'stop');put('ti',24,'r:h C3:s:gr C3:s:gr C3:q r:q')
for m in (21,23):
 put('bd',m,'u:q r:q r:h');put('bells',m,'C5:q r:q r:h')
put('bd',24,'r:h u:q r:q');put('cy',21,'u:w:ls');dynamics('cy',21,'f');put('cy',24,'r:h u:h:ls');put('bells',24,'r:h C5:h:ts')
for m in (21,22,23):put('hp',m,'C4:e G3:e C4:e G4:e F#4:e E4:e D4:e E4:e')
put('hp',24,'C4:e G3:e C4:e G4:e:ts G4:h:te:ts')
for p in ('hp','pf'):
 put(p,21,'Ab1+Ab2:w',2);put(p,22,'F1+F2:w',2);put(p,23,'C2+C3:w:ts',2);put(p,24,'C2+C3:w:te:ts',2)
for p,n,last in [('v1','G4','C5'),('v2','C4','G4'),('va','G3','F#4')]:
 for m in (21,22,23):put(p,m,' '.join([n+':e:st']*8))
 put(p,24,' '.join([n+':e:st']*4)+f' {last}:h:tr:ts');dynamics(p,24,'mp',8)
for p in ('vc','cb'):
 for m,n in [(21,'Ab2'),(22,'F2'),(23,'C3')]:put(p,m,' '.join([n+':e:st']*8))
 put(p,24,'C3:e:st C3:e:st C3:e:st C3:e:st '+('C2:h:tr:ts' if p=='vc' else 'C3:h:ts'));dynamics(p,24,'mp',8)
# ---- 结束：04_extend_24.py ----

# ---- 原录入段：04_extend_45.py ----
# PDF87 m25–45.
SYSTEMS.update((25,33,42));TIME_CHANGES.update({25:(3,4),42:(4,4)});KEY_CHANGES[42]=1
TEMPOS.update({25:92,39:81,41:60,42:104});REHEARSALS.update({25:'C',42:'D'})
# Open arcs at the end of the harp/bells system mean let ring; these parts then rest.
for p,st in [('hp',1),('hp',2),('bells',1)]:
 for e in data[p][24][st]:
  if e.get('tie_start'):e.pop('tie_start');e['let_ring']=True
# Restore the internal harp eighth-to-half tie in m24.
data['hp'][24][1][3]['tie_start']=True;data['hp'][24][1][3].pop('let_ring',None)
for m,s in {25:'r:h Eb5:q:ss',26:'F4+D5:h C5:q',27:'F4+D5:h G4+Eb5:q:se',28:'A4+F#5:h:ss G4+Eb5:e. Eb5:s',29:'F#4+D5:h:ts F#4+D5:e.:te C5:s',30:'E4+Bb4:h:ts E4+Bb4:e:te C5:e:se',31:'F4+D5:h.:ts:ss',32:'F4+D5:h.:te:se',33:'A4+F#5:h:ss Bb4+G5:q',34:'C5+A5:h D5+Bb5:q:se',35:'Eb5+C6:h:ss F#5+D6:q',36:'G5+Eb6:h F#5+D6:q:se',37:'C5+A5:h.:tr:ts',38:'C5+A5:h.:tr:te',39:'A4+F#5:q Bb4+G5:q C5+A5:q',40:'D5+Bb5:q Eb5+C6:q F#5+D6:q:ts',41:'F#5+D6:h:te r:q'}.items():put('pf',m,s)
dynamics('pf',25,'mp')
for m in range(25,39):
 put('pf',m,'C2+C3:h.'+(':te' if m not in (31,33) else '')+(':ts' if m not in (30,32,38) else ''),2)
put('pf',39,'D2+D3:h.:ts',2);put('pf',40,'D2+D3:h.:te:ts',2);put('pf',41,'D2+D3:h:te r:q',2)
for p,n in [('v1','C5'),('v2','G4'),('va','F#4'),('vc','C2'),('cb','C3')]:
 for m in range(25,33):
  pitch='F4' if p=='va' and m>=30 else n
  put(p,m,pitch+':h.'+('' if p=='cb' else ':tr')+('' if p=='va' and m==30 else ':te')+('' if m==32 or p=='va' and m==29 else ':ts'))
 words(p,25,'poco a poco decresc.')
# Written accidentals in these chromatic figures remain active within the bar.
put('v1',42,tri('D6:s:acc:ss C#6:s Bb5:s')+seq('A5:t G5:t F#5:t Eb5:t D5:s:se r:s r:e')+tri('C6:s:acc:ss Bb5:s A5:s')+tri('G5:s F#5:s Eb5:s')+seq('D5:s:se r:s r:e'))
put('v2',42,seq('r:q')+tri('D5:s:acc:ss C5:s Bb4:s')+seq('A4:t G4:t F#4:t Eb4:t D4:s:se r:s r:e')+tri('D5:s:acc:ss C5:s Bb4:s')+seq('A4:t G4:t F#4:t Eb4:t'))
put('va',42,tri('D5:s:acc:ss C#5:s Bb4:s')+seq('A4:t G4:t F#4:t Eb4:t D4:s:se r:s r:e')+tri('C5:s:acc:ss Bb4:s A4:s')+tri('G4:s F#4:s Eb4:s')+tri('D4:s Eb4:s F#4:s')+seq('G4:t A4:t Bb4:t C#5:t'))
put('v1',43,'D6:s:st C6:s:st D6:s:st Eb6:s:st G6:e:ss F#6:s:st:se Eb6:s:st D6:q r:q')
put('v2',43,'D4:s:st:se C5:s:st D5:s:st Eb5:s:st G5:e:ss F#5:s:st:se Eb5:s:st D5:q r:q')
put('va',43,'D5:s:st:se r:s D4:s:st Eb4:s:st G4:e:ss F#4:s:st:se Eb4:s:st D4:q r:q')
for p in ('vc','cb'):
 put(p,42,'D3:w:tr:ts');put(p,43,'D3:w:tr:te')
for p in ('v1','v2','va','vc','cb'):dynamics(p,42,'ff',4 if p=='v2' else 0)
for p in ('hn12','hn34'):
 put(p,44,'E4+A4:w:stop');put(p,45,'A4+E5:w:stop');words(p,44,'gestopft');dynamics(p,44,'mp');wedge(p,44,'crescendo');wedge(p,45,'stop');dynamics(p,45,'f');wedge(p,45,'diminuendo')
for m in (44,45):
 put('vc',m,'D2+A2:e:st r:s D2+A2:s:ts D2+A2:e:te C2+G2:e:st D2+A2:e:st r:s D2+A2:s:ts D2+A2:e:te C2+G2:e:st')
 put('cb',m,'D3:e:st r:s D3:s:ts D3:e:te C3:e:st D3:e:st r:s D3:s:ts D3:e:te C3:e:st')
words('vc',44,'div.');dynamics('vc',44,'f');dynamics('cb',44,'f')
# ---- 结束：04_extend_45.py ----

# ---- 原录入段：04_extend_53.py ----
# PDF88, first two systems, m46–53.
SYSTEMS.update((46,50))
for p in ('hn12','hn34'):wedge(p,46,'stop')
def pen_oct(es,octaves):
 out=copy.deepcopy(es)
 for e in out:
  if e.get('pitch') and e['pitch'] not in ('r','u','slash'):
   e['pitch']='+'.join(n[:-1]+str(int(n[-1])+octaves) for n in e['pitch'].split('+'))
 return out
pen_cl2={'D5':'E5','C5':'D5','Bb4':'C5','A4':'B4','G4':'A4','F#4':'G#4','D4':'E4'}
mel46='r:e r:s D5:s:ss D5:s C5:s C5:s Bb4:s Bb4:s A4:s A4:s G4:s G4:s F#4:s F#4:s D4:s:se'
mel47='F#4:e:ss F#4:s G4:s A4:q:ts A4:e:te A4:s G4:s A4:s Bb4:s D5:s C5:s:se'
mel48='Bb4:e:ss Bb4:s A4:s A4:q:ts A4:e:te F#4:s D4:s F#4:s G4:s A4:s Bb4:s:se'
mel51='F#4:e:ss F#4:s G4:s A4:q:ts A4:e:te A4:s Bb4:s D5:s C5:s Bb4:s A4:s:se'
mel52='G4:h:ts G4:e:te:ss F#4:s D4:s F#4:s G4:s A4:s Bb4:s:se'
for m,s in [(46,mel46),(47,mel47),(48,mel48),(50,mel46),(51,mel51),(52,mel52)]:
 es=seq(s)
 for p in ('ob','v2'):put(p,m,es)
 for p in ('fl','v1'):put(p,m,pen_oct(es,1))
 put('cl',m,pen_shift(es,pen_cl2));put('va',m,pen_oct(es,-1))
for p,n in [('fl','A5'),('ob','A4'),('cl','B4'),('v1','A5'),('v2','A4'),('va','A3')]:
 dynamics(p,46,'f',3)
 for m in (49,53):
  es=seq(n+':w');es[0]['mordent']=True;put(p,m,es)
vc_first='D2+A2:e:st r:s D2+A2:s:ts D2+A2:e:te C2+G2:e:st'
cb_first='D3:e:st r:s D3:s:ts D3:e:te C3:e:st'
put('vc',46,vc_first+' D2+A2:s D2+A2:s r:s D2+A2:s:ts D2+A2:e:te:st C2+G2:e:st')
put('cb',46,cb_first+' D3:s D3:s r:s D3:s:ts D3:e:te:st C3:e:st')
put('vc',47,vc_first+' D2+A2:s C2+G2:s D2+A2:e E2+Bb2:e:st G2+D3:e:st')
put('cb',47,cb_first+' D3:s C3:s D3:e D3:e:st G3:e:st')
for m in (48,50,51):
 put('vc',m,vc_first+' '+vc_first);put('cb',m,cb_first+' '+cb_first)
put('vc',49,seq(vc_first+' G2+D3:e F2+C3:e')+tri('D2+A2:s E2+Bb2:s D2+A2:s')+seq('C2+G2:e'))
put('cb',49,seq(cb_first+' D3:e C3:e')+tri('A2:s Bb2:s A2:s')+seq('G2:e'))
put('vc',52,'C2+G#2:e:st r:s D2+A2:s:ts D2+A2:e:te C2+G2:e:st '+vc_first)
put('cb',52,'C3:e:st r:s D3:s:ts D3:e:te C3:e:st '+cb_first)
put('vc',53,vc_first+' D2+A2:e:st r:s D2+A2:s:ts D2+A2:e:te D2+A2:e:st')
put('cb',53,cb_first+' D3:e:st r:s D3:s:ts D3:e:te D3:e:st')
# ---- 结束：04_extend_53.py ----

# ---- 原录入段：04_extend_57.py ----
# PDF88, bottom system m54–57.
SYSTEMS.add(54);REHEARSALS[54]='E'
def pen_vocal(p,m,s,ls):put(p,m,s);lyrics(p,m,ls)
pen_vocal('vo1',54,'A4:q G4:s A4:s A4:e G4:q E4:s F#4:s G4:e',['さあ','そ','の','き','ば','ぬ','き','ま'])
pen_vocal('vo1',55,'F#4:h:ts F#4:e:te r:e r:q',['しょう','ー'])
pen_vocal('vo1',56,'A4:q G4:s A4:s C5:e G4:q F#4:s G4:s C4:e',['に','げ','ま','ど','う','と','ら','の'])
pen_vocal('vo1',57,'D4:h:ts D4:e:te r:e r:q',['こ','ー'])
for p,ns in [('v1',['D5','F#5','G5']),('v2',['D4','F#4','G4']),('va',['D3','F#3','G3'])]:
 for m in (54,56):put(p,m,'r:h r:q r:s '+':s:ss '.join(ns[:1])+':s:ss '+ns[1]+':s '+ns[2]+':s')
 dynamics(p,54,'mf',13)
put('v1',55,'F#5:e F#5:s G5:s A5:e D5:s E5:s F#5:e F#5:s G5:t G#5:t A5:q:se')
put('v2',55,'F#4:e F#4:s G4:s A4:e D4:s E4:s F#4:e F#4:s G4:t G#4:t A4:q:se')
put('va',55,pen_oct(data['v2'][55][1],-1))
put('v1',57,seq('F#5:e F#5:s G5:s A5:e D5:s E5:s F#5:e')+tri('F#5:s G5:s G#5:s')+seq('A5:e. D5:t E5:t:se'))
put('v2',57,seq('F#4:e F#4:s G4:s A4:e D4:s E4:s F#4:e')+tri('F#4:s G4:s G#4:s')+seq('A4:e. G4:t A4:t:se'))
put('va',57,seq('F#3:e F#3:s G3:s A3:e D3:s E3:s F#3:e')+tri('F#3:s G3:s G#3:s')+seq('A3:e. D4:t E4:t:se'))
put('vc',54,'Bb2+F3:h G2+D3:h');dynamics('vc',54,'mf')
putv('vc',55,1,'F#3:e:ss F#3:s G3:s A3:e D3:s E3:s F#3:e F#3:s G3:s A3:q:se')
putv('vc',55,2,'D3:e.:ss G2:s D3:q D3:e. G2:s D3:q:se')
putv('vc',56,1,'F3:h G3:q:ts G3:s:te:ss D3:s F#3:s G3:s:se');putv('vc',56,2,'Bb2:h G2:h')
putv('vc',57,1,'F#3:e:ss F#3:s G3:s A3:e D3:s E3:s F#3:e F#3:s G3:s A3:q:se')
putv('vc',57,2,'A2:e. A2:s A2:q D3:e. D3:s D3:q')
put('cb',54,'Bb2:h G2:h');put('cb',55,'D3:e.:ss G2:s D3:q D3:e. G2:s D3:q:se');put('cb',56,'Bb2:h G2:h');put('cb',57,'A2:e. A2:s A2:q D3:e. D3:s D3:q');dynamics('cb',54,'mf')
for p in ('v1','v2','va','vc','cb'):wedge(p,57,'crescendo')
# ---- 结束：04_extend_57.py ----

# ---- 原录入段：04_extend_63.py ----
# PDF89, m58–63, visually read from the scanned full score.
KEY_CHANGES[58]=-1;SYSTEMS.add(58)
put('fl',58,'F5:e.:ss F5:s:ts F5:e:te Bb5:e:ts Bb5:q:te G5:q')
put('fl',59,'G5:e. A5:s:ts A5:e:te F5:e:ts F5:q.:te:se E5:s:ss F5:s')
put('fl',60,'G5:e. A5:s:ts A5:e:te C6:e:ts C6:q:te A5:q')
put('fl',61,seq('C6:e. D6:s:ts D6:e:te A5:e:ts A5:q:te:se')+sept('G5:s:ss A5:s B5:s C6:s D6:s E6:s F#6:s'))
put('fl',62,'G6:h. F#6:q');put('fl',63,'E6:h A5:h:se')
put('cl',58,'G4:e.:ss G4:s:ts G4:e:te C5:e:ts C5:q:te A4:q')
put('cl',59,'A4:e. B4:s:ts B4:e:te G4:e:ts G4:q.:te:se F#4:s:ss G4:s')
put('cl',60,'A4:e. B4:s:ts B4:e:te D5:e:ts D5:q:te B4:q')
put('cl',61,seq('D5:e. E5:s:ts E5:e:te B4:e:ts B4:q:te:se')+sept('A4:s:ss B4:s C#5:s D5:s E5:s F#5:s G#5:s'))
put('cl',62,'A5:h. G#5:q');put('cl',63,'F#5:h B4:h:se')
put('ob',62,'G5:h.:ss F#5:q');put('ob',63,'E5:h A4:h:se')
for p in ('fl','cl'):dynamics(p,58,'f');direction(p,58,'words','a2')
dynamics('ob',62,'f')
for p in ('hn12','hn34'):
 put(p,58,'r:q C4:q:ss G4:e. A4:s:ts A4:e:te B4:e')
 put(p,59,'A4:q. E5:e:ts E5:h:te:se')
 put(p,60,'r:h G4:e.:ss A4:s:ts A4:e:te C5:e')
 put(p,61,'D5:q C5:q G5:h:se')
 put(p,62,'r:h F#4:e.:ss G#4:s:ts G#4:e:te A4:e')
 put(p,63,'B4:h E5:h:se');dynamics(p,58,'f',4);direction(p,58,'words','a2 open',4)
for p,a,b in [('bs','E2+B2','F#2+C#3'),('tb','G3+B3','A3+C#4'),('bt','D3','E3'),('tu','E2','F#2')]:
 put(p,62,a+':w');put(p,63,b+':w');dynamics(p,62,'mf')
put('glock',62,'G4:h. F#4:q');put('glock',63,'E4:h A3:h');dynamics('glock',62,'f')
pen_vocal('vo1',58,'F4:e. F4:s:ts F4:e:te C5:e:ts C5:q:te A4:q',['あ','ま','ー','た','ー','の'])
pen_vocal('vo1',59,'G4:e. A4:s:ts A4:e:te F4:e:ts F4:q.:te E4:s F4:s',['ほ','し','ー','が','ー','み','ち'])
pen_vocal('vo1',60,'G4:e. A4:s:ts A4:e:te C5:e:ts C5:q:te A4:q',['し','る','ー','べ','ー','と'])
pen_vocal('vo1',61,'C5:e. D5:s:ts D5:e:te A4:e:ts A4:h:te',['な','れ','ー','ば','ー'])
pen_vocal('vo1',62,'G4:e. A4:s:ts A4:e:te B4:e:ts B4:q:te G4:q',['わ','た','ー','し','ー','は'])
pen_vocal('vo1',63,'A4:e. A4:s:ts A4:e:te C#5:e:ts C#5:h:te',['ぶ','たい','ー','へ','ー'])
put('v1',58,'F5:h.:ss:ts F5:e:te E5:s F5:s')
put('v1',59,'G5:e. A5:s:ts A5:e:te A5:e:ts A5:q.:te G5:s F5:s:se')
put('v1',60,'G5:h:ss F5:h:se');put('v1',61,'Bb5:q:ss A5:q G5:q:se F5:e.:ss G5:t A5:t:se')
put('v1',62,'B5:h.:ss D6:q:se');put('v1',63,'C#6:e.:ss A5:s:ts A5:e:te A5:e:ts A5:q:te F#5:q:se')
for m in range(58,64):put('va',m,pen_oct(data['v1'][m][1],-1))
put('v2',58,'C5:h.:ss:ts C5:e:te C5:s D5:s')
put('v2',59,'E5:e. F5:s:ts F5:e:te F5:e:ts F5:q.:te E5:s D5:s:se')
put('v2',60,'E5:h:ss C5:h:se');put('v2',61,'D5:q:ss C5:q Bb4:q:se A4:e.:ss B4:t C5:t:se')
put('v2',62,'D5:h.:ss F#5:q:se');put('v2',63,'E5:e.:ss C#5:s:ts C#5:e:te C#5:e:ts C#5:q:te A4:q:se')
for p in ('vc','cb'):
 for m,n in [(58,'A2'),(59,'Bb2'),(60,'C3'),(61,'D3'),(63,'F#2')]:put(p,m,' '.join([n+':e:st']*8))
 put(p,62,' '.join(['E3:e:st']*(3 if p=='vc' else 4)+['E2:e:st']*(5 if p=='vc' else 4)))
for p in ('v1','v2','va','vc','cb'):wedge(p,58,'stop');dynamics(p,58,'f')
# ---- 结束：04_extend_63.py ----

# ---- 原录入段：04_extend_68.py ----
# PDF90 m64–68. Time signature changes at 67.
SYSTEMS.add(64);TIME_CHANGES[67]=(6,8)
for p,ns,ch in [('fl',['Bb5','F6','E6','C6'],'F6+A6'),('ob',['Bb4','F5','E5','C5'],'F5+A5'),('cl',['C5','G5','F#5','D5'],'C5+B5')]:
 put(p,64,' '.join(n+':q:acc' for n in ns));put(p,65,ch+':w');wedge(p,65,'diminuendo');wedge(p,66,'stop')
put('bs',64,'G2+D3:h A2+E3:h');put('tb',64,'Bb3+D4:h C4+E4:h');put('bt',64,'F3:h G3:h');put('tu',64,'G1:h A1:h')
for p in ('hn12','hn34'):put(p,64,'F4+A4:q:acc A4+C5:q:acc G4+B4:q:acc B4+D5:q:acc')
for p,n in [('bs','B1+F3'),('hn12','C5+E5'),('hn34','A4+E5'),('tb','D4+F4'),('bt','A3'),('tu','B1')]:
 put(p,65,n+':w:ts');put(p,66,n+':h.:te r:q');wedge(p,64,'crescendo');wedge(p,65,'stop');dynamics(p,65,'f');wedge(p,65,'diminuendo');wedge(p,66,'stop',12)
put('bd',64,'u:w:tr:ts');put('bd',65,'u:q:te r:q r:h');dynamics('bd',64,'p');wedge('bd',64,'crescendo');wedge('bd',65,'stop');dynamics('bd',65,'f')
put('bells',65,'D5:w:ls');dynamics('bells',65,'f')
put('glock',64,'Bb3:q:acc F4:q:acc E4:q:acc C4:q:acc');put('glock',65,'A4:w:acc')
pen_vocal('vo1',64,'Bb4:q D5:q C5:q E5:q',['な','が','れ','つ']);pen_vocal('vo1',65,'D5:w',['く'])
for p,a,b in [('v1','D5','E5'),('v2','F4','G4'),('va','D4','E4'),('vc','G2','A2'),('cb','G2','A2')]:put(p,64,' '.join([a+':e:st']*4+[b+':e:st']*4))
put('v1',65,seq('F5:h.')+tri('E5:s:ss D5:s C5:s')+tri('Bb4:s A4:s G4:s'))
put('v1',66,'F4:h.:se A4:s D5:s F#5:s G5:s')
put('v1',67,seq('A5:s')+tri('G5:t:ss A5:t G5:t')+seq('F#5:s D5:s:se r:s C5:s G5:s F#5:s D5:s C5:s Bb4:s A4:s'))
put('v1',68,'C5:s Bb4:s A4:s G4:s F#4:s D4:s F#4:s D4:s G4:s D4:s A4:s D4:s')
for m in range(65,69):put('va',m,pen_oct(data['v1'][m][1],-1))
put('v2',65,seq('A4:h.')+tri('A4:s:ss Ab4:s G4:s')+tri('F4:s E4:s D4:s'))
put('v2',66,'C4:h.:se D4:s G4:s A4:s C5:s')
put('v2',67,seq('D5:s')+tri('C5:t:ss D5:t C5:t')+seq('A4:s A4:s:se r:s G4:s D5:s C5:s A4:s G4:s F#4:s D4:s'))
put('v2',68,'A4:s G4:s F#4:s D4:s C4:s A3:s D4:s A3:s E4:s A3:s F4:s A3:s')
for p in ('vc','cb'):
 put(p,65,' '.join(['B2:e:st']*8));put(p,66,' '.join(['B2:e:st']*6)+' r:q')
put('vc',67,'D2:e:st r:s D2:s r:s D2:s C2:s D2:s r:s D2:s r:s D2:s')
put('vc',68,'D2:e:st r:s D2:s r:s D2:s D2:e:st D2:e:st r:e')
for m in (67,68):put('cb',m,pen_oct(data['vc'][m][1],1))
for p in ('v1','v2','va'):dynamics(p,66,'ff',12)
for p in ('vc','cb'):dynamics(p,67,'ff')
put('ti',67,'D3:s:gr D3:s:gr D3:q r:e r:q.');dynamics('ti',67,'f')
for m in (67,68):
 put('pf',m,'A4+D5+A5:e. A4+D5:s r:e r:q.')
 put('pf',m,'D2+D3:e. D2:s r:s D2:s D1:q D1:e',2)
dynamics('pf',67,'f')
# ---- 结束：04_extend_68.py ----

# ---- 原录入段：04_extend_74.py ----
# PDF91 m69–74.
SYSTEMS.add(69);TEMPOS[71]=114;TEMPO_UNITS={71:('quarter',1,76)}
def pen_eighths(p,m,ns,art='st'):put(p,m,' '.join(n+':e'+(':'+art if art else '') for n in ns.split()))
for p in ('fl','ob'):
 pen_eighths(p,69,'G4+C5 F4+Bb4 G4+C5 A4+D5 Bb4+Eb5 C5+F#5')
 pen_eighths(p,70,'D5+G5 Eb5+A5 F#5+Bb5 G5+C6 A5+D6 Bb5+Eb6')
pen_eighths('cl',69,'A3+D4 G3+C4 A3+D4 B3+E4 C4+F4 D4+G#4')
pen_eighths('cl',70,'E4+A4 F4+B4 G#4+C5 A4+D5 B4+E5 C5+F5')
pen_eighths('fl',73,'A4+D5 Bb4+Eb5 D5+F#5 Eb5+G5 F5+A5 A5+Bb5')
pen_eighths('cl',73,'B3+E4 C4+F4 E4+G#4 F4+A4 G4+B4 B4+C5')
for p,ns in [('fl','G5+C6 A5+D6 Bb5+Eb6 D6+F#6 E6+G6 F6+A6'),('ob','G4+C5 A4+D5 C5+Eb5 D5+F#5 Eb5+G5 F5+A5'),('cl','A4+D5 B4+E5 C5+F5 D5+F#5 E5+G5 F#5+A5')]:
 pen_eighths(p,74,ns)
 for n in data[p][74][1][3:]:n['art']='accent';n['articulations']=['accent']
# Oboe last three pitches are thirds in the source: D5/F#5, Eb5/G5, F5/A5.
for p in ('hn12','hn34'):
 pen_eighths(p,73,'E4+A4 F4+Bb4 A4+C#5 Bb4+D5 C5+E5 E5+F5')
 pen_eighths(p,74,'D4+G4 E4+A4 G4+Bb4 A4+C#5 Bb4+D5 C5+E5')
 for n in data[p][74][1][3:]:n['art']='accent';n['articulations']=['accent']
pen_eighths('tr23',73,'B3+E4 C4+F4 E4+G#4 F4+A4 G4+B4 B4+C5');direction('tr23',73,'words','senza sordino')
pen_eighths('tr23',74,'D4+A4 E4+B4 F4+C5 G#4+D5 A4+E5 B4+F#5')
pen_eighths('tr1',74,'D5 E5 F5 F#5 G5 A5')
for p in ('tr1','tr23'):
 for n in data[p][74][1][3:]:n['art']='accent';n['articulations']=['accent']
for p,n in [('tb','A2+D3'),('bt','D2'),('tu','D2')]:
 for m in (71,72,73):put(p,m,n+':e:st r:s '+n+':s r:e r:q.')
 dynamics(p,71,'mf')
for p,n in [('tb','A3+D4'),('bt','D2'),('tu','D2'),('bs','D2+D3')]:pen_eighths(p,74,' '.join([n]*6))
put('vc',69,'D2:e:st r:s D2:s r:s D2:s C2:s D2:s r:s D2:s r:e');put('vc',70,'D2:e:st r:s D2:s r:s D2:s D2:e:st D2:e:st D2:e:st')
for m in (71,72,73):put('vc',m,'D2:e:st r:s D2:s r:e r:q.')
pen_eighths('vc',74,'D2 D2 D2 D2 D2 D2')
for m in range(69,75):put('cb',m,pen_oct(data['vc'][m][1],1))
for m in (69,70,73):
 es=copy.deepcopy(data['vc'][m][1])
 for n in es:
  if n.get('pitch') and n['pitch']!='r':n['pitch']+='+'+pen_oct([n],1)[0]['pitch']
 put('bs',m,es)
put('ti',69,'D3:s:gr D3:s:gr D3:q r:e r:q.');put('ti',70,'D3:e. D3:s D3:e D3:e D3:e D3:e')
for m in (71,72,73):put('ti',m,'D3:e. D3:s r:e r:q.')
pen_eighths('ti',74,'D3 D3 D3 D3 D3 D3','');dynamics('ti',71,'mf')
for p in ('bd','cy'):put(p,71,'u:h.:ls');dynamics(p,71,'f')
put('bd',74,'u:e u:e u:e u:e u:e u:e');put('bells',71,'D5:h.:ls');dynamics('bells',71,'f')
pen_eighths('glock',74,'C4 D4 Eb4 E4 F4 G4')
for n in data['glock'][74][1][3:]:n['art']='accent';n['articulations']=['accent']
for m in (69,70):put('pf',m,copy.deepcopy(data['pf'][67][1]))
for m in (69,71,72,73):put('pf',m,copy.deepcopy(data['pf'][67][2]),2)
put('pf',70,'D2+D3:e. D2:s r:s D2:s D1+D2:e D1+D2:e D1+D2:e',2)
put('pf',71,'D5:s C#5:s D5:s Eb5:s D5:s C#5:s D5:s C#5:s D5:s Eb5:s D5:s C#5:s')
pen_eighths('pf',72,'D4+D5 G4+C#5+G5 A4+A5 D5+G5+D6 Eb5+Eb6 F#5+F#6','')
pen_eighths('pf',73,'D5+D6 Eb5+Eb6 F#5+F#6 G5+G6 A5+A6 Bb5+Bb6','')
pen_eighths('pf',74,'C5+G5+C6 D5+D6 Eb5+Eb6 F#5+D6+F#6 G5+E6+G6 A5+F6+A6','')
put('pf',74,' '.join(['D2+D3:e']*6),2)
pen_eighths('v1',69,'C5 Bb4 C5 D5 Eb5 F#5');pen_eighths('v1',70,'G5 A5 Bb5 C6 D6 Eb6')
put('v1',71,'D4:s:ss C#4:s D4:s:se Eb4:s:st D4:s:st C#4:s:st D4:s:ss C#4:s D4:s:se Eb4:s:st D4:s:st C#4:s:st')
pen_eighths('v1',72,'D4 G4 A4 D5 Eb5 F#5');pen_eighths('v1',73,'D5 Eb5 F#5 G5 A5 Bb5')
put('v1',74,'C6:e:st D6:e:st Eb6:e:st F#6:s:acc F#6:s:acc G6:s:acc G6:s:acc A6:s:acc A6:s:acc')
for m in range(69,75):put('va',m,pen_oct(data['v1'][m][1],-1))
pen_eighths('v2',69,'G4 F4 G4 A4 Bb4 C5');pen_eighths('v2',70,'D5 Eb5 F#5 G5 A5 Bb5')
put('v2',71,'A3:s:ss G#3:s A3:s:se Bb3:s:st A3:s:st A3:s:st A3:s:ss G#3:s A3:s:se Bb3:s:st A3:s:st A3:s:st')
pen_eighths('v2',72,'A3 D4 Eb4 F#4 A4 D5');pen_eighths('v2',73,'A4 Bb4 D5 Eb5 F#5 A5')
put('v2',74,'G5:e:st A5:e:st C6:e:st D6:s:acc D6:s:acc Eb6:s:acc Eb6:s:acc F#6:s:acc F#6:s:acc')
for p in ('fl','ob','cl','bs','v1','v2','va','vc','cb'):
 dynamics(p,69,'f');wedge(p,69,'crescendo');wedge(p,70,'stop',10);dynamics(p,70,'ff',10)
for p in ('v1','v2','va','vc','cb'):dynamics(p,71,'f')
wedge('ti',70,'crescendo');wedge('ti',70,'stop',10);dynamics('ti',70,'ff',10)
for p in ('fl','cl','bs','hn12','hn34','tr23','tb','bt','tu','pf','v1','v2','va','vc','cb'):
 wedge(p,73,'crescendo');wedge(p,74,'stop',10);dynamics(p,74,'ff',10)
for p in ('fl','cl','bs','hn12','hn34','tr23'):dynamics(p,73,'f')
for p in ('ob','tr1','ti','bd','glock'):wedge(p,74,'crescendo');wedge(p,74,'stop',10);dynamics(p,74,'ff',10)
for p in ('ob','glock'):dynamics(p,74,'f')
# ---- 结束：04_extend_74.py ----

# ---- 原录入段：04_extend_81.py ----
# PDF92 m75–81.
SYSTEMS.add(75);TIME_CHANGES.update({75:(4,4),77:(6,4),78:(3,4),80:(4,4)});TEMPOS[75]=160
for p,n in [('fl','D6+G6'),('ob','D5+G5'),('cl','E5+A5'),('bs','G2+G3'),('hn12','A4+D5'),('hn34','A4+D5'),('tr1','A5'),('tr23','A4+A5'),('tb','G3+D4'),('bt','G2'),('tu','G2'),('ti','G2')]:put(p,75,n+':e:acc r:e r:q r:h')
for p in ('bd','cy'):put(p,75,'u:w:acc:ls')
put('bells',75,'G4:w:acc:ls');put('glock',75,'G4+G5:w')
put('pf',75,'G5+D6+G6:q. G5+G6:e G5+G6:e F#5+F#6:e F#5+F#6:e Eb5+Eb6:e');dynamics('pf',75,'ff')
put('pf',76,'Eb5+Eb6:e D5+D6:e D5+D6:e C5+C6:e C5+C6:e D5+D6:e E5+E6:e D5+D6:e')
put('pf',77,'D5+D6:h G5+G6:h A5+A6:h');put('pf',78,'D5+D6:h G5+G6:q:ts');put('pf',79,'G5+G6:q:te A5+A6:h')
put('pf',80,'Eb5+Eb6:h D5+D6:h');put('pf',81,'C5+C6:h Bb4+Bb5:h')
put('pf',75,'G1+G2:w:ts',2);put('pf',76,'G1+G2:w:te',2);put('pf',77,'A1+A2:w.',2)
put('pf',78,'B1+B2:h.:ts',2);put('pf',79,'B1+B2:h.:te',2);put('pf',80,'C2+C3:w:ts',2);put('pf',81,'C2+C3:w:te',2)
for p,n in [('v1','G6'),('v2','D6'),('va','G5')]:
 for m,r in [(75,'w'),(76,'w'),(77,'w.'),(78,'h.'),(79,'h.'),(80,'w'),(81,'w')]:put(p,m,n+':'+r+':tr'+(':te' if m>75 else '')+(':ts' if m<81 else ''))
for p in ('vc','cb'):
 put(p,75,'G2:w:ts');put(p,76,'G2:w:te');put(p,77,'A2:w.');put(p,78,'B2:h.:ts');put(p,79,'B2:h.:te');put(p,80,'C3:w:ts');put(p,81,'C3:h:te '+('C2' if p=='vc' else 'C3')+':h')
for p in ('v1','v2','va','vc','cb'):wedge(p,75,'diminuendo');wedge(p,76,'stop');dynamics(p,76,'mf')
# ---- 结束：04_extend_81.py ----

# ---- 原录入段：04_extend_87.py ----
# PDF93 m82–87.
SYSTEMS.add(82);REHEARSALS[84]='F';TEMPOS[84]=88
def pen_triplets(p,m,ns,r='q',art='',st=1):
 ns=ns.split();es=[]
 for i in range(0,len(ns),3):es+=tri(' '.join(n+':'+r+(':'+art if art else '') for n in ns[i:i+3]))
 put(p,m,es,st)
for p,ns in [('fl','G4 C5 D5 Eb5 G5 C6'),('cl','A4 D5 E5 F5 A5 D6'),('v1','G4 C5 D5 Eb5 G5 C6'),('v2','D4 G4 C5 C5 D5 Eb5'),('va','G3 C4 D4 Eb4 G4 C5'),('vc','D2 D3 D3 D3 D3 D3'),('cb','D3 D3 D3 D3 D3 D3')]:pen_triplets(p,82,ns)
for p in ('hn12','hn34'):pen_triplets(p,82,'D4 G4 A4 Bb4 D5 G5',art='acc');direction(p,82,'words','a2')
for p,n in [('bs','D2+D3'),('tb','D3+A3'),('bt','D3'),('tu','D2'),('ti','D3')]:pen_triplets(p,82,' '.join([n]*6),art='acc')
for p,ns in [('fl','A5 A5 D6 D6 C6 C6 Eb6 Eb6 G6 G6 C7 C7'),('ob','A4 A4 D5 D5 C5 C5 Eb5 Eb5 G5 G5 C6 C6'),('v1','A5 A5 D6 D6 C6 C6 Eb6 Eb6 G6 G6 C7 C7'),('v2','D5 D5 A5 A5 G5 G5 G5 G5 C6 C6 D6 D6'),('va','A4 A4 D5 D5 C5 C5 Eb5 Eb5 G5 G5 C6 C6')]:
 pen_triplets(p,83,ns,'e')
 for n in data[p][83][1][6:]:n['art']='accent';n['articulations']=['accent']
for p,ns in [('cl','D5+F5 F5+A5 A5+D6'),('hn12','G4+Bb4 Bb4+D5 D5+G5'),('hn34','G4+Bb4 Bb4+D5 D5+G5')]:put(p,83,seq('r:h')+tri(' '.join(n+':q:acc' for n in ns.split())))
for p,ns in [('tr1','B4 E5 D5 F5 A5 D6'),('tr23','E4+B4 B4+E5 A4+D5 D5+F5 F5+A5 A5+D6'),('bs','D2+D3 D2+D3 D2+D3 D2+A2 D2+A2 D2+A2'),('tb','A3+D4 A3+D4 A3+D4 A3+D4 A3+D4 A3+D4'),('bt','D3 D3 D3 D2 D2 D2'),('tu','D2 D2 D2 D2 D2 D2'),('ti','D3 D3 D3 D3 D3 D3'),('bd','u u u u u u')]:pen_triplets(p,83,ns,art='acc')
pen_triplets('vc',83,'D3 D3 D3 D3 D2 D2');pen_triplets('cb',83,'D3 D3 D3 D3 D3 D3')
pen_triplets('pf',82,'G3+G4 C4+C5 D4+D5 Eb4+Eb5 G4+G5 C5+C6');pen_triplets('pf',83,'A4+A5 D5+D6 C5+C6 Eb5+Eb6 G5+G6 C6+C7',art='acc')
pen_triplets('pf',82,'D1+D2 D2+D3 D2+D3 D2+D3 D2+D3 D2+D3',st=2);pen_triplets('pf',83,'D2+D3 D2+D3 D2+D3 D2+D3 D1+D2 D1+D2',st=2)
put('pf',84,'D6+D7:w');put('pf',85,'D5+D6:w');put('pf',86,'A4+A5:w');put('pf',87,'D5+D6:h.:ts D5+D6:e:te C#6:s:ss C6:s:se')
wedge('pf',84,'diminuendo');wedge('pf',85,'stop');dynamics('pf',85,'p')
for p in ('fl','cl','bs','hn12','hn34','tb','bt','tu','ti'):dynamics(p,82,'f')
for p in ('ob','bd'):dynamics(p,83,'f')
for p in ('fl','v1','v2','va','vc','cb','pf'):wedge(p,82,'crescendo');wedge(p,83,'stop',Fraction(40,3));dynamics(p,83,'ff',Fraction(40,3))
for p in ('ob','bs','tr1','tr23','tb','bt','tu','ti','bd'):wedge(p,83,'crescendo');wedge(p,83,'stop',Fraction(40,3));dynamics(p,83,'ff',Fraction(40,3))
for p in ('cl','hn12','hn34'):wedge(p,83,'crescendo',8);wedge(p,83,'stop',Fraction(40,3));dynamics(p,83,'ff',Fraction(40,3))
# ---- 结束：04_extend_87.py ----

# ---- 原录入段：04_extend_106.py ----
# PDF94, three systems m88–106.
SYSTEMS.update({88,97,102});TIME_CHANGES.update({91:(3,4),97:(6,8)});TEMPOS.update({92:81,97:106.5});TEMPO_UNITS[97]=('quarter',1,71);REHEARSALS[97]='G'
put('pf',88,'A5:s:gr:ss Bb5:s:gr A5:h:se G4+G5:q:ss:ts G4+G5:e:te F#4+F#5:s Eb4+Eb5:s')
put('pf',89,'D4+D5:h.:se C5:e:ss Bb4:e');put('pf',90,'A4:h. G4:q');put('pf',91,'A4:h.:se')
for m in (88,89,90):put('pf',m,'A1+A2:w:ts'+(':te' if m>88 else ''),2)
put('pf',91,'A1+A2:h.:te',2)
put('pf',92,'D4+Eb4+G4+Ab4:h.');put('pf',92,'Ab1+Ab2:h.',2);dynamics('pf',92,'sff')
for m,s in [(93,'A3+E4+A4:h.'),(94,'Bb3+Bb4:h.'),(95,'F4+Bb4+F5:h.'),(96,'E4+Bb4+E5:h.')]:put('pf',m,s);put('pf',m,'G1+G2:h.'+(':te' if m>93 else '')+(':ts' if m<96 else ''),2)
dynamics('pf',93,'p')
put('v1',88,'E5:h:tr Eb5:h:tr');put('v1',89,'D5:h:tr C#5:h:tr:ts');put('v1',90,'C#5:w:tr:te:ts');put('v1',91,'C#5:h.:tr:te')
put('v2',88,'A4:h:tr Ab4:h:tr');put('v2',89,'G4:h:tr F#4:h:tr:ts');put('v2',90,'F#4:w:tr:te:ts');put('v2',91,'F#4:h.:tr:te')
put('va',88,'F4:h:tr E4:h:tr');put('va',89,'Eb4:h:tr D4:h:tr:ts');put('va',90,'D4:h:tr:te Eb4:h:tr:ts');put('va',91,'Eb4:h.:tr:te')
for p in ('vc','cb'):
 for m in (88,89,90):put(p,m,'A3:w:tr:ts'+(':te' if m>88 else ''))
 put(p,91,'A3:h.:tr:te')
for p in ('v1','v2','va','vc','cb'):dynamics(p,88,'p')
put('pf',97,seq('D5+F5:s:ss G5:s:se A5:e:st D5+F5:s:ss A5:s D5+Bb5:e:se')+tri('D5+A5:s:ss Bb5:s A5:s')+seq('A4+G5:e:se:st'))
put('pf',97,'D3:s:ss E3:s:se F3:e:st D3:s:ss F3:s G3:e:se:st F3:e:st E3:e:st',2)
put('pf',98,'D5+F5:e:st G5:e:st A5:e:st C#5+E5:e:st F5:e:st G5:e:st');put('pf',98,'D3:e:st E3:e:st F3:e:st A2:e:st B2:e:st C#3:e:st',2)
put('pf',99,seq('A4+D5+F5+A5:e:st r:e r:e Bb5:e:st')+tri('A5:s:ss Bb5:s A5:s')+seq('G5:e:se:st'))
put('pf',99,'A2:s:ss F3:s A3:s D4:s F4:e:se G4:e:st F4:e:st E4:e:st',2)
put('pf',100,'A4+D5+F5:e:st A4+D5+A5:q:acc A4+C#5+E5:e:acc A4+C#5:e:st A4+C#5:e:st');put('pf',100,'D4:e:st F4:e:acc A3:e:st E4:e:acc A3:e:st C#4:e:st',2)
put('pf',101,'F5+Bb5+F6:q:acc F5+C6+G6:q:acc F5+Bb5+F6:q:acc');put('pf',101,'r:e Bb1+Bb2:e r:e Bb1+Bb2:e r:e Bb1+Bb2:e',2)
put('v1',97,seq('A5:e:st D5:e. A5:s Bb5:e:st')+tri('A5:s:ss Bb5:s A5:s')+seq('G5:e:se:st'))
put('v1',98,'F5:e:st G5:e:st A5:e:st E5:e:st F5:e:st G5:e:st')
put('v1',99,seq('A5:e:st A4:s D5:s F5:s A5:s Bb5:e:st')+tri('A5:s:ss Bb5:s A5:s')+seq('G5:e:se:st'))
put('v1',100,seq('F5:e F5:s A5:s D6:s F6:s')+tri('E6:s:ss F6:s E6:s:se')+seq('D6:e:st C#6:e:st'))
put('v1',101,'E5+E6:q:acc F5+F6:q:acc E5+E6:q:acc')
for n in data['v1'][101][1]:n['down_bow']=True
dynamics('pf',97,'mf');dynamics('v1',97,'mf');words('v1',97,'solo');dynamics('v1',101,'ff')
put('pf',102,'G5+Bb5+D6+G6:h.:ts');put('pf',103,'G5+Bb5+D6+G6:h.:te')
put('pf',102,'G1+G2:h.:ts',2);put('pf',103,'G1+G2:h.:te',2);put('pf',104,'A1+A2:h.',2)
put('pf',104,'G5+Bb5+D6+G6:e:acc G6:t:ss E6:t C#6:t A5:t G5:t E5:t C#5:t A4:t G4:t E4:t C#4:t B3:t A3:t B3:t C#4:t E4:t G4:t A4:t B4:t C#5:t')
put('pf',105,'E5:t G5:t A5:t B5:t C#6:t E6:t:se G6:e.:ts D6+G6:q.:tr')
data['pf'][105][1][-1]['tie_stop_pitches']={'G6'}
words('pf',104,'tempo rubato',2);words('pf',105,'rit.');wedge('pf',104,'diminuendo',10);wedge('pf',105,'stop',3);dynamics('pf',105,'p',3)
put('v1',102,'G5+G6:h:acc E4:s:ss F4:s G4:s A4:s');data['v1'][102][1][0]['down_bow']=True
put('v1',103,'Bb4:s C#5:s D5:s E5:s F5:s G5:s A5:s Bb5:s C#6:s D6:s E6:s F6:s:se')
put('v1',104,'G6:h.:ts');put('v1',105,'G6:q.:te:ts G6:e:te G6:s E6:s:ss E6:s C#6:s:se')
put('v1',106,'C#6:s:ss B5:s:se B5:s:ss G5:s:se G5:s:ss E5:s:se E5:s:ss C#5:s:ts C#5:q:te:se');data['v1'][106][1][-1]['articulations']=['breath-mark']
# ---- 结束：04_extend_106.py ----

# ---- 原录入段：04_extend_130.py ----
# PDF95 m107–130, mostly piano and reduced string texture.
SYSTEMS.update({107,117,124});REHEARSALS.update({107:'H',113:'I'});TEMPOS.update({107:122,113:74,130:69})
TIME_CHANGES.update({107:(4,4),117:(5,4),118:(4,4),119:(3,4),120:(4,4),123:(3,4),124:(4,4),125:(3,4),126:(4,4),129:(5,4),130:(4,4)})
for m in range(107,111):
 flags=(':te' if m>107 else '')+(':ts' if m<110 else '')
 put('pf',m,'D3+D4:w'+flags);put('pf',m,'D1+D2:w'+flags,2);put('v1',m,'D4:w'+flags)
for p in ('pf','v1'):dynamics(p,107,'f')
wedge('v1',109,'diminuendo');wedge('v1',111,'stop')
for p,n in [('bd','u'),('bells','D5')]:put(p,113,n+':w:ls');dynamics(p,113,'f');put(p,120,n+':w:ls');dynamics(p,120,'f')
for m in (113,114):put('pf',m,'D5+A5+D6:w:ts'+(':te' if m==114 else ''))
put('pf',115,'D5+A5+D6:h.:te A5+C#6:e:ss Bb5+D6:e:se');put('pf',116,'Bb5+A6:w:acc');dynamics('pf',113,'f')
for m in range(113,117):put('pf',m,'D1+D2:w'+(':te' if m>113 else '')+(':ts' if m<116 else ''),2)
for p,n in [('v1','D4'),('v2','A3')]:
 for m in range(113,117):put(p,m,n+':w:tr:ts'+(':te' if m>113 else ''))
 put(p,117,n+':h:tr:te '+('C4' if p=='v1' else 'G3')+':q:tr:ts '+('C4' if p=='v1' else 'G3')+':h:tr:te')
 put(p,118,n+':w:tr:ts');put(p,119,n+':h.:tr:te');dynamics(p,113,'p')
words('v1',113,'tutti')
for m in (113,114,115):put('va',m,'D3:w:tr:ts'+(':te' if m>113 else ''))
put('va',116,'D3:q:tr:te D3:h.:tr:ts');put('va',117,'D3:w:tr:te:ts D3:q:tr:te:ts');put('va',118,'D3:q:tr:te Eb3:h:tr D3:q:tr:ts');put('va',119,'D3:h.:tr:te');dynamics('va',113,'p')
put('vc',113,'D2:w:tr:ts');put('vc',114,'D2:w:tr:te:ts');put('vc',115,'D2:h:tr:te Eb2:h:tr');dynamics('vc',113,'p')
put('pf',120,'F#4+D5:h. C5+G5:q');dynamics('pf',120,'p')
put('pf',121,'A4+F#5:h.:ts A4+F#5:e:te Eb5:e');put('pf',122,'Eb5:s:gr:ss D5:w:se:ts');put('pf',123,'D5:h.:te')
for m in (120,121,122):put('pf',m,'D1+D2:w'+(':ts' if m!=121 else ':te'),2)
put('pf',123,'D1+D2:h.:te',2)
put('pf',124,'F4+D5:e:ss A4+F5:e G4+E5:e Bb4+G5:e A4+F5:e C5+A5:e Bb4+G5:e D5+Bb5:e');put('pf',125,'C5+A5:h.:se');words('pf',124,'tempo rubato')
put('pf',126,seq('G5+E6:h.')+tri('F5+D6:e:ss:ten E5+C6:e:ten D5+Bb5:e:ten'))
put('pf',127,'C5+A5:h:se Bb4+G5:h')
put('pf',128,'F4+D5:e:ss A4+F5:e G4+E5:e Bb4+G5:e A4+F5:e C5+A5:e Bb4+G5:e D5+Bb5:e:ts')
put('pf',129,'D5+Bb5:h:te:se r:q r:h');put('pf',130,'A5+A6:w')
put('pf',124,'D1+D2:w:ts',2);put('pf',125,'D1+D2:h.:te',2);put('pf',126,'C1+C2:w',2);put('pf',127,'G1+G2:w',2);put('pf',128,'A1+A2:w:ts',2);put('pf',129,'A1+A2:h:te r:q r:h',2)
for p,ns in [('v1','A4 Bb4 C5 D5 E5 F5 G5'),('v2','F4 G4 A4 Bb4 C5 D5 E5'),('va','A3 Bb3 C4 D4 E4 F4 G4')]:
 es=seq('r:h r:q r:e')+sept(' '.join(n+':t' for n in ns.split()));es[3]['slur_start']=True;es[-1]['slur_stop']=True;put(p,130,es);dynamics(p,130,'f',14)
# ---- 结束：04_extend_130.py ----

# ---- 原录入段：04_extend_133.py ----
# PDF96 upper system m131–133.
SYSTEMS.add(131);TIME_CHANGES[131]=(7,4);TEMPOS.update({131:74,133:92});REHEARSALS[131]='J';words('fl',131,'accel.',4)
for p in ('hn12','hn34'):
 for m,n in [(131,'E5'),(132,'G5')]:put(p,m,seq('r:q C4:q')+tri('D4:q G4:q A4:q')+seq(n+':h.'))
 put(p,133,'D5:h A4:h B4:h E5:q');dynamics(p,131,'f',4);words(p,131,'a2',4)
put('tr1',131,'r:w G5:h.');put('tr1',132,'r:w B5:h.');put('tr1',133,'A5:h E5:h F#5:h B5:q')
put('tr23',131,'r:w B4+E5:h.');put('tr23',132,'r:w D5+G5:h.');put('tr23',133,'A4+A5:h E4+E5:h F#4+F#5:h B4+B5:q')
for p in ('tr1','tr23'):dynamics(p,131,'f',16)
for m,ns in [(131,('F3+D4','Bb2','Bb1')),(132,('D3+B3','G2','G1')),(133,('E3+A3','A2','A1'))]:
 for p,n in zip(('tb','bt','tu'),ns):put(p,m,n+':w:ts '+n+':h.:te')
for p in ('tb','bt','tu'):dynamics(p,131,'f')
for m,n in [(131,'B2'),(132,'G2')]:
 put('ti',m,n+':s:gr '+n+':s:gr '+n+':q r:q r:q r:w')
 for p in ('bd','cy'):put(p,m,'u:w:ls r:q r:h')
 put('bells',m,'D5:w:ts D5:h.:te')
for p in ('ti','bd','cy','bells'):dynamics(p,131,'f')
for m,n in [(131,'Bb1+Bb2'),(132,'G1+G2'),(133,'A1+A2')]:
 put('pf',m,'A4+D5+F5+A5:q D5+F5+A5+D6:q C5+E5+G5+C6:q A4+D5+F5+A5:q G4+C5+E5+G5:q C5+E5+G5+C6:q A4+D5+F5+A5:q')
 put('pf',m,n+':w:ts '+n+':h.:te',2)
dynamics('pf',131,'ff')
put('v1',131,'A5:q:ss D6:h.:ts D6:e.:te E6:s F6:s E6:s D6:s A5:s F5:s E5:s D5:s A4:s:se')
put('v2',131,'F5:q:ss A5:h.:ts A5:e.:te C6:s D6:s C6:s A5:s F5:s D5:s C5:s A4:s F4:s:se')
put('va',131,pen_oct(data['v1'][131][1],-1))
put('v1',132,'D5:e.:ss E5:s F5:e. G5:s A5:h:ts A5:e:te:se C6:s:ss D6:s E6:e. A5:s A5:s G5:s F5:s E5:s:se')
put('v2',132,'A4:e.:ss C5:s D5:e. E5:s F5:h:ts F5:e:te:se F5:s:ss G5:s A5:e. F5:s F5:s E5:s C5:s A4:s:se')
put('va',132,'F4:e.:ss G4:s A4:e C5:e D5:h:ts D5:e:te:se D5:s:ss E5:s F5:e. A4:s A4:s G4:s F4:s E4:s:se')
pen_eighths('v1',133,'F5 D5 D5 A4 D5 A4 D5 A4 D5 A4 F5 A4 D5 A4')
pen_eighths('v2',133,'D5 A4 A4 F4 A4 F4 A4 F4 A4 F4 D5 A4 D5 A4')
pen_eighths('va',133,'F4 D4 D4 A3 D4 A3 D4 A3 D4 A3 F4 A3 D4 A3')
for p in ('vc','cb'):
 put(p,131,'Bb2:w.:ts Bb2:q:te');put(p,132,'G2:w.:ts G2:q:te');pen_eighths(p,133,' '.join([('D2' if p=='vc' else 'A2')]*14));dynamics(p,131,'f')
for p in ('v1','v2','va','vc','cb'):dynamics(p,133,'mf');wedge(p,133,'crescendo');wedge(p,134,'stop') if N>=134 else None
# ---- 结束：04_extend_133.py ----

# ---- 原录入段：04_extend_138.py ----
# PDF96 lower system m134–138.
SYSTEMS.add(134);TIME_CHANGES[134]=(4,4);TEMPOS.update({134:85,137:114});KEY_CHANGES[137]=-3;REHEARSALS[137]='K';words('fl',134,'rit.',4)
put('pf',134,'F4+A4+D5+F5:q A4+D5+F5+A5:q G4+C5+E5+G5:q C5+E5+G5+C6:q');put('pf',134,'Bb1+Bb2:w',2)
put('pf',135,'A4+D5+G5+A5:q D5+G5+B5+D6:q B4+E5+G5+B5:q G5+C#6+E6+G6:q');data['pf'][135][1][-1]['tie_start_pitches']={'C#6','E6','G6'}
put('pf',135,'A1+A2:w',2);put('pf',136,'G5+C#6+E6+G6:w');data['pf'][136][1][0]['tie_stop_pitches']={'C#6','E6','G6'};put('pf',136,'A1+A2:w',2)
put('pf',137,'Bb4+D5+Eb5+G5:h Eb6+G6+Bb6+Eb7:h');direction('pf',137,'octave-shift','down',8)
put('pf',138,'D6+F6+Bb6+D7:h G5+Bb5+D6+G6:h');put('pf',137,'C2+C3:w',2);put('pf',138,'Bb1+Bb2:w',2);dynamics('pf',137,'f')
put('v1',134,'F5:e:st D5:t:ss E5:t F5:t G5:t A5:e:se:st F5:t:ss G5:t A5:t Bb5:t C6:e:se:st A5:t:ss Bb5:t C6:t D6:t E6:e:se:st D5:t:ss E5:t F5:t G5:t')
put('v2',134,'D5:e:st A4:t:ss C5:t D5:t E5:t F5:e:se:st D5:t:ss E5:t F5:t G5:t A5:e:se:st F5:t:ss G5:t A5:t Bb5:t C6:e:se:st A4:t:ss C5:t D5:t E5:t')
put('va',134,pen_oct(data['v1'][134][1],-1))
put('v1',135,'A5:e:se:st A4:t:ss Bb4:t C5:t D5:t E5:e:se:st D5:t:ss E5:t F5:t G5:t A5:e:se:st G5:e:st G6:q:tr:ts')
put('v2',135,'F5:e:se:st D4:t:ss E4:t F4:t G4:t A4:e:se:st A4:t:ss Bb4:t C5:t D5:t E5:e:se:st C#5:e:st C#6:q:tr:ts')
put('va',135,pen_oct(data['v1'][135][1],-1))
for p,n in [('vc','F2'),('cb','Bb2')]:pen_eighths(p,134,' '.join([n]*8))
for p,n in [('vc','E2'),('cb','A2')]:put(p,135,' '.join([n+':e:st']*6)+' '+n+':q:tr:ts')
for p,n in [('v1','G6'),('v2','C#6'),('va','G5'),('vc','E2'),('cb','A2')]:put(p,136,n+':w:tr:te');data[p][136][1][0]['fermata']=True
for st in (1,2):data['pf'][136][st][0]['fermata']=True
for p in ('v1','v2','va','vc','cb'):
 wedge(p,134,'stop');dynamics(p,134,'f');wedge(p,135,'crescendo',8);wedge(p,135,'stop',12);dynamics(p,135,'ff',12)
for p,n,a,b in [('v1','G4','F4','Bb4'),('v2','Eb4','D4','F4'),('va','C4','Bb3','D4'),('vc','C3','Bb2','Bb2')]:
 pen_eighths(p,137,' '.join([n]*8));pen_eighths(p,138,' '.join([a]*4+[b]*4));dynamics(p,137,'mf')
put('cb',137,'C3:e:st r:e C3:e:st r:e C3:e:st r:e C3:e:st r:e');put('cb',138,'Bb2:e:st r:e Bb2:e:st r:e Bb2:e:st r:e Bb2:e:st Bb2:e:st');dynamics('cb',137,'mf')
pen_vocal('vo1',137,'Eb4:h D4:h',['ま','だ']);pen_vocal('vo1',138,'F4:h Eb4:h',['ま','だ'])
# ---- 结束：04_extend_138.py ----

# ---- 原录入段：04_extend_149.py ----
# PDF97 m139–149. Piano octave line continues from m137.
SYSTEMS.update({139,145})
def pen_pf8(m,s):put('pf',m,pen_oct(seq(s),1))
for m,s in {
139:'C5+Eb5+G5+C6:h Bb4+Eb5+F5+Bb5:h',140:'Bb4+Eb5+G5+Bb5:h Eb4+G4+Bb4+Eb5:h',141:'G4+Ab4+C5+G5:h F4+Ab4+C5+F5:h',142:'Bb4+Eb5+G5+Bb5:h Eb4+G4+Bb4+Eb5:h',143:'G4+C5+Eb5+G5:h F4+A4+C5+F5:h',144:'Ab4+B4+D5+Ab5:h G4+B4+D5+G5:h',145:'Bb3+D4+Eb4+G4:h G4+C5+Eb5+G5:h',146:'F4+Bb4+D5+F5:h Bb3+D4+F4+Bb4:h',147:'C4+Eb4+G4+C5:h Bb3+Eb4+F4+Bb4:h',148:'Bb3+Eb4+F4+Bb4:h Eb3+G3+Bb3+Eb4:h',149:'G3+C4+Eb4+G4:h F3+C4+D4+Eb4:h'}.items():pen_pf8(m,s)
for m,n in [(139,'Ab1+Ab2'),(140,'G1+G2'),(141,'F1+F2'),(142,'G1+G2'),(143,'A1+A2'),(145,'C2+C3'),(146,'Bb1+Bb2'),(147,'Ab1+Ab2'),(148,'G1+G2'),(149,'F1+F2')]:put('pf',m,n+':w',2)
put('pf',144,'B1+B2:h D2+D3:h',2)
for m,s,ls in [(139,'G4:h F4:h',['こ','こ']),(140,'Bb4:h Eb4:h',['か','ら']),(141,'C4:h G4:h',['あ','ゆ']),(142,'F4:h Bb3:h',['み','を']),(143,'G4:h F4:h',['と','め']),(144,'Ab4:h G4:h',['な','い']),(145,'Eb4:h D4:h',['わ','が']),(146,'F4:h Bb4:h',['み','ち']),(147,'C5:h Eb4:h',['ゆ','め']),(148,'Bb4:h Eb4:h',['ゆ','め']),(149,'C4:h G4:h',['あ','き'])]:pen_vocal('vo1',m,s,ls)
for m,s,ls in [(145,'r:q C5:q Bb4:q Ab4:q',['け','む','る']),(146,'r:q Bb4:q Eb5:q Eb4:q',['け','し','き']),(147,'r:q C4:q Eb4:q Ab4:q',['は','て','る']),(148,'G4:h Bb4:h',['ゆ','め']),(149,'r:q Ab4:q G4:q Eb4:q',['ゆ','め','に'])]:pen_vocal('vo2',m,s,ls)
for p,rows in {
'v1':{139:('C5','Bb4'),140:('Bb4','Eb5'),141:('G4','F4'),142:('Bb4','Eb4'),143:('G4','F4'),145:('G4','G4'),146:('F4','Bb4'),147:('C5','Bb4'),148:('Bb4','Eb5'),149:('G4','F4')},
'v2':{139:('G4','G4'),140:('G4','Bb4'),141:('Eb4','D4'),142:('G4','Bb3'),143:('D4','C4'),145:('Eb4','Eb4'),146:('D4','F4'),147:('G4','G4'),148:('G4','Bb4'),149:('Eb4','D4')},
'va':{139:('Eb4','Eb4'),140:('Eb4','G4'),141:('C4','C4'),142:('Eb4','G3'),143:('C4','A3'),145:('C4','C4'),146:('Bb3','D4'),147:('Eb4','Eb4'),148:('Eb4','G4'),149:('C4','C4')}}.items():
 for m,(a,b) in rows.items():pen_eighths(p,m,' '.join([a]*4+[b]*4))
put('v1',144,seq('Ab4:e:st Ab4:e:st Ab4:e:st Ab4:e:st G4:e:st G4:e:st G4:e:st')+tri('Eb4:s:ss F4:s F#4:s'))
put('v2',144,seq('D4:e:st D4:e:st D4:e:st D4:e:st D4:e:st D4:e:st D4:e:st')+tri('C4:s:ss Db4:s D4:s'))
put('va',144,seq('F3:e:st F3:e:st F3:e:st F3:e:st B3:e:st B3:e:st B3:e:st')+tri('A3:s:ss Bb3:s B3:s'))
for p in ('v1','v2','va'):data[p][145][1][0]['slur_stop']=True
for p in ('vc','cb'):
 for m,n in [(139,'Ab2'),(140,'G2'),(141,'F2'),(142,'G2'),(143,'A2'),(145,'C3'),(146,'Bb2'),(147,'Ab2'),(148,'G2'),(149,'F2')]:pen_eighths(p,m,' '.join([n]*8))
 pen_eighths(p,144,'B2 B2 B2 B2 D3 D3 D3 D3')
put('cb',139,'Ab2:e:st r:e Ab2:e:st Ab2:e:st Ab2:e:st Ab2:e:st Ab2:e:st Ab2:e:st')
put('cb',140,'G2:e:st r:e G2:e:st r:e G2:e:st r:e G2:e:st G2:e:st')
put('fl',145,'C6:w:ss');put('fl',146,seq('D6:h.:se')+sept('G5:s:ss Ab5:s Bb5:s C6:s D6:s Eb6:s F6:s'))
put('fl',147,'G6:h.:ts G6:e:te F6:s Eb6:s');put('fl',148,'D6:h Bb5:h:se');put('fl',149,'C6:w:ss')
for m in range(145,150):put('ob',m,pen_oct(data['fl'][m][1],-1));put('bs',m,pen_oct(data['fl'][m][1],-2))
put('cl',145,'D4+D5:w:ss');put('cl',146,seq('E4+E5:h.:se')+sept('A3+A4:s:ss Bb3+Bb4:s C4+C5:s D4+D5:s E4+E5:s F4+F5:s G4+G5:s'))
put('cl',147,'A4+A5:h.:ts A4+A5:e:te G4+G5:s F4+F5:s');put('cl',148,'E4+E5:h C4+C5:h:se');put('cl',149,'D4+D5:w:ss')
for p in ('fl','ob','cl','bs'):dynamics(p,145,'mf')
for p in ('fl','ob','bs'):words(p,145,'a2')
for p in ('hn12','hn34'):put(p,149,'r:q Bb4:q:ss A4:q G4:q');dynamics(p,149,'mf',4);words(p,149,'a2',4)
# ---- 结束：04_extend_149.py ----

# ---- 原录入段：04_extend_154.py ----
# PDF98 m150–154, manually read from the five-bar system.
SYSTEMS.add(150);REHEARSALS[153]='L'
put('fl',150,'Bb5:q. D6:e:ts D6:q:te Eb6:q');put('fl',151,'F6:h.:ts F6:e:te:se Eb6:s:ss F6:s');put('fl',152,'G6:w:se')
for m in (150,151,152):
 put('ob',m,pen_oct(data['fl'][m][1],-1));put('bs',m,pen_oct(data['fl'][m][1],-2))
put('cl',150,'C4+C5:q. E4+E5:e:ts E4+E5:q:te F4+F5:q');put('cl',151,'G4+G5:h.:ts G4+G5:e:te:se F4+F5:s:ss G4+G5:s');put('cl',152,'A4+A5:w:se')
put('fl',153,seq('r:h r:q')+sept('G5:s:ss Ab5:s Bb5:s C6:s D6:s Eb6:s F6:s'));put('fl',154,'G6:h Bb5:h:se')
for m in (153,154):put('ob',m,pen_oct(data['fl'][m][1],-1))
put('cl',153,seq('r:h r:q')+sept('A4:s:ss Bb4:s C5:s D5:s E5:s F5:s G5:s'));put('cl',154,'A5:h C5:h:se')
for p in ('fl','ob','cl'):dynamics(p,153,'f',12)
words('cl',153,'a2',12)
put('bs',153,'Ab2+Eb3:w');put('bs',154,'Eb2+Eb3:w');dynamics('bs',153,'mf')
for p in ('hn12','hn34'):
 put(p,150,'F4:w:se');put(p,151,'r:q D5:q:ss C5:q Bb4:q');put(p,152,'A4:w:se');direction(p,152,'wedge','crescendo')
 put(p,153,'Bb4+D5:w');dynamics(p,153,'f');direction(p,153,'wedge','stop')
 put(p,154,'C5:q.:ss Bb4:e:ts Bb4:e:te A4:e F4:q:se');words(p,154,'a2')
for p,ns in [('tb',['Ab3+C4','G3+Bb3']),('bt',['Eb3','Eb3']),('tu',['Ab1','Eb2'])]:
 for m,n in zip((153,154),ns):put(p,m,n+':w')
 dynamics(p,153,'mf')
put('ti',152,'r:h G2:h:tr');dynamics('ti',152,'p',8);direction('ti',152,'wedge','crescendo',8)
put('ti',153,'C3:q r:q r:h');dynamics('ti',153,'f');direction('ti',153,'wedge','stop')
put('hp',152,seq('r:h')+seq('G2:t:gr A2:t:gr B2:t:gr Cb3:t:gr D3:t:gr Eb3:t:gr F3:t:gr')+[{'forward':True,'dur':Fraction(8)}],2)
data['hp'][152][2][-2]['gliss_start']=True;words('hp',152,'gliss.',8,2);dynamics('hp',152,'f',8,2)
put('hp',153,'G6:q r:q r:h');data['hp'][153][1][0]['gliss_stop']=True
for m,s in {150:'Bb4+Eb5+F5+Bb5:h Eb4+G4+Bb4+Eb5:h',151:'G4+C5+Eb5+G5:h F4+C5+Eb5+F5:h',152:'A4+Bb4+D5+Bb5:h G4+Bb4+D5+G5:h',153:'C4+Eb4+G4+C5:q. C5+Eb5+G5+C6:e:ts C5+Eb5+G5+C6:h:te',154:'Bb3+Eb4+G4+Bb4:q. G4+Bb4+D5+G5:e:ts G4+Bb4+D5+G5:h:te'}.items():pen_pf8(m,s)
for m,n in [(150,'G1+G2'),(151,'A1+A2'),(153,'Ab1+Ab2'),(154,'Eb2+Eb3')]:put('pf',m,n+':w',2)
put('pf',152,'B1+B2:h D2+D3:h',2)
for m,s,ls in [(150,'F4:h Bb3:h',['ら','め']),(151,'G4:h F4:h',['る','な']),(152,'Ab4:h G4:q r:q',['か','れ'])]:pen_vocal('vo1',m,s,ls)
for m,s,ls in [(150,'r:q Bb3:q Eb4:q G4:q',['す','が','り']),(151,'C5:h C5:e. D5:s:ts D5:e:te Eb5:e',['か','す','み','ー','を']),(152,'F5:h D5:q r:e G4:s Bb4:s',['く','え','か','り']),(153,'C5:h:ts C5:e:te Bb4:e:ts Bb4:s:te G4:e.',['た','ー','せ','ー','り']),(154,'Eb4:h:ts Eb4:e:te r:e r:e G4:s Bb4:s',['ふ','ー','こ','な'])]:pen_vocal('vo2',m,s,ls)
for p,rows in {'v1':{150:('Bb4','Eb4'),151:('G4','F4')},'v2':{150:('G4','Bb3'),151:('Eb4','D4')},'va':{150:('D4','G3'),151:('C4','C4')}}.items():
 for m,(a,b) in rows.items():pen_eighths(p,m,' '.join([a]*4+[b]*4))
for p,a,b,run in [('v1','Ab4','G4','G4:s:ss Ab4:s Bb4:s:se'),('v2','F4','D4','Eb4:s:ss F4:s G4:s:se'),('va','D4','B3','C4:s:ss Db4:s D4:s:se')]:
 put(p,152,seq(' '.join([a+':e:st']*4)+f' {b}:q:st {b}:e:st')+tri(run));direction(p,152,'wedge','crescendo',8);direction(p,153,'wedge','stop')
for p,s,t in [('v1','C5:q:ss Eb5:q:se D5:q:ss Bb4:q:se','G4:q:ss D5:q:se Eb5:q:ss Bb4:q:se'),('v2','Ab4:q:ss C5:q:se Bb4:q:ss G4:q:se','Eb4:q:ss Bb4:q:se Bb4:q:ss G4:q:se'),('va','Eb4:q:ss G4:q:se F4:q:ss D4:q:se','Bb3:q G4:h:ss D4:q:se')]:put(p,153,s);put(p,154,t);dynamics(p,153,'f')
for p in ('vc','cb'):
 for m,n in [(150,'G2'),(151,'A2'),(153,'Ab2'),(154,'Eb2' if p=='vc' else 'Eb3')]:pen_eighths(p,m,' '.join([n]*8))
 pen_eighths(p,152,'B2 B2 B2 B2 D3 D3 D3 D3');direction(p,152,'wedge','crescendo',8);direction(p,153,'wedge','stop');dynamics(p,153,'f')
# ---- 结束：04_extend_154.py ----

# ---- 原录入段：04_extend_159.py ----
# PDF99 m155–159.
SYSTEMS.add(155)
put('fl',157,seq('r:h r:q')+sext('G5:s:ss Ab5:s Bb5:s C6:s D6:s Eb6:s'));put('fl',158,'F6:h Bb5:h:se')
for m in (157,158):put('ob',m,pen_oct(data['fl'][m][1],-1))
put('cl',157,seq('r:h r:q')+sext('A4:s:ss Bb4:s C5:s D5:s E5:s F5:s'));put('cl',158,'G5:h C5:h:se');put('cl',159,'D4+D5:h:acc A4+A5:h:acc')
for p,ns in [('bs',['Ab2+Eb3','C2+Eb3','Ab2+Eb3','G2+Eb3','D2+E3']),('tb',['Ab3+C4','G3+C4','Ab3+C4','G3+Bb3','G3+C4']),('bt',['Eb3','Eb3','Eb3','Eb3','E3']),('tu',['Ab1','C2','Ab1','G1','D2'])]:
 for m,n in zip(range(155,160),ns):put(p,m,n+':w')
for p in ('hn12','hn34'):
 put(p,155,'G4:q.:ss A4:e:ts A4:e:te Bb4:q C5:e');put(p,156,'D5:w:se');put(p,157,'Bb4+D5:w');put(p,158,'C5:q.:ss Bb4:e:ts Bb4:e:te A4:e F4:q:se');words(p,158,'a2');put(p,159,'G4:h:acc D5:h:acc')
for m in (155,157):pen_pf8(m,'C4+Eb4+G4+C5:q. C5+Eb5+G5+C6:e:ts C5+Eb5+G5+C6:h:te')
pen_pf8(156,'r:e D4+D5:e:ss Eb4+Eb5:e G4+G5:e D5+D6:e Eb5+Eb6:e Bb4+Bb5:q:se')
direction('pf',158,'octave-shift','stop')
put('pf',158,'Bb3+Eb4+F4+Bb4:q. G5+Bb5+Eb6+G6:e:ts G5+Bb5+Eb6+G6:h:te');put('pf',159,'A3+C4+E4+A4:q. A5+C6+E6+A6:e:ts A5+C6+E6+A6:h:te')
for m,n in [(155,'Ab1+Ab2'),(156,'C2+C3'),(157,'Ab1+Ab2'),(158,'G1+G2'),(159,'D2+D3')]:put('pf',m,n+':w',2)
for m,s,ls in [(155,'C5:h r:q r:e D5:s Eb5:s',['す','だ','け']),(156,'D5:h:ts D5:e:te G4:e:ts G4:s:te Bb4:e.',['は','ー','お','ー','まえ']),(157,'C5:h:ts C5:e:te Bb4:e:ts Bb4:s:te G4:e.',['の','ー','ほ','ー','し']),(158,'Eb4:h r:q G4:q',['は','く']),(159,'E4:h C5:h',['ず','ぼ'])]:pen_vocal('vo2',m,s,ls)
for p in ('v1','v2','va'):put(p,155,copy.deepcopy(data[p][153][1]))
for p,s in [('v1','G4:e:ss Bb4:e C5:e Eb5:e:se Bb5:e:ss C6:e G5:e Eb5:e:se'),('v2','Eb4:e:ss G4:e Bb4:e C5:e:se G5:e:ss Ab5:e Eb5:e C5:e:se'),('va','Bb3:e:ss G4:e Bb4:e D5:e:se F5:e:ss G5:e Eb5:e Bb4:e:se')]:put(p,156,s)
for p,s in [('v1','Bb5:h:ts Bb5:e:te Ab5:e:ts:ss Ab5:s:te F5:e.:se'),('v2','Ab5:h:ts Ab5:e:te Eb5:e:ts:ss Eb5:s:te C5:e.:se'),('va','Eb5:h:ts Eb5:e:te C5:e:ts:ss C5:s:te Ab4:e.:se')]:put(p,157,s)
for p,a,b,run in [('v1','Eb5','Bb4','D5:q:ss Eb5:q Bb4:q:se'),('v2','Bb4','G4','Bb4:q:ss Bb4:q G4:q:se'),('va','G4','Eb4','F4:q:ss G4:q Eb4:q:se')]:put(p,158,seq(f'{a}:q:ss {b}:q:se')+tri(run))
put('v1',159,seq('E5:h C5:q.')+tri('Ab5:s:ss A5:s Bb5:s'))
put('v2',159,seq('C5:h A4:q.:ts')+tri('A4:s:te:ss F5:s F#5:s'))
put('va',159,seq('A4:h F4:q.')+tri('B4:s:ss C5:s Db5:s'))
for p in ('vc','cb'):
 for m,n in [(155,'Ab2'),(156,'C2' if p=='vc' else 'C3'),(157,'Ab2'),(158,'G2'),(159,'D3')]:pen_eighths(p,m,' '.join([n]*8))
# ---- 结束：04_extend_159.py ----

# ---- 原录入段：04_extend_170.py ----
# PDF100, m160–170; chromatic triplets and the following chamber texture.
SYSTEMS.update({160,166});KEY_CHANGES[166]=-5
put('cl',160,'F#4+F#5:h:acc C#5+C#6:h:acc')
for p in ('hn12','hn34'):put(p,160,'B4:h:acc F#5:h:acc')
put('hn12',161,'B4+F#5:w');put('hn34',161,'Ab4+D5:w')
put('tb',160,'G3+B3:w');put('tb',161,'B3+E4:w');put('bt',160,'E3:w');put('bt',161,'G3:w')
put('tu',160,'A1:w:ts');put('tu',161,'A1:w:te')
put('bs',160,'A2+E3:w:ss');put('bs',161,'A2+G3:w:se');data['bs'][160][1][0]['tie_start_pitches']={'A2'};data['bs'][161][1][0]['tie_stop_pitches']={'A2'}
for p,ns in [('fl',['Eb5+Ab5','E5+A5','F5+Bb5','F#5+B5','G5+C6','Ab5+Db6','A5+D6','Bb5+Eb6','B5+E6','C6+F6','Db6+F#6','D6+G6']),('cl',['F4+Bb4','F#4+B4','G4+C5','G#4+C#5','A4+D5','Bb4+Eb5','B4+E5','C5+F5','C#5+F#5','D5+G5','Eb5+G#5','E5+A5'])]:
 es=[]
 for i in range(0,12,3):es+=tri(' '.join(n+':e' for n in ns[i:i+3]))
 for i in (0,6):es[i]['slur_start']=True;es[i+5]['slur_stop']=True
 put(p,161,es)
put('ob',161,pen_oct(data['fl'][161][1],-1))
for p in ('fl','ob','cl'):dynamics(p,161,'mf');direction(p,161,'wedge','crescendo');direction(p,161,'wedge','stop',16);dynamics(p,161,'f',16)
for p,n in [('ti','E3'),('bd','u')]:put(p,161,n+':w:tr');dynamics(p,161,'p');direction(p,161,'wedge','crescendo');direction(p,161,'wedge','stop',16);dynamics(p,161,'f',16)
put('pf',160,'G3+B3+C4+E4:q. G5+B5+C6+E6:e:ts G5+B5+C6+E6:h:te');put('pf',160,'A1+A2:w',2)
put('pf',161,'r:e '+' '.join(['G4+B4+C5+E5:e:ten']*5)+' G4+B4+C5+E5:q:ten');put('pf',161,'A1+A2:w',2);dynamics('pf',161,'mf',2);direction('pf',161,'wedge','crescendo',2)
put('pf',162,'G4+C5+Eb5+G5:w');dynamics('pf',162,'f');direction('pf',162,'wedge','stop')
pen_pf8(163,'C5+Eb5+G5+C6:w');direction('pf',163,'octave-shift','down');direction('pf',164,'octave-shift','stop');put('pf',164,'Bb3+Eb4+F4+Bb4:w')
pen_pf8(165,'Bb4+Eb5+F5+Bb5:w');direction('pf',165,'octave-shift','down');direction('pf',166,'octave-shift','stop');put('pf',166,'Bb3+Db4+G4+Ab4:w')
pen_pf8(167,'Eb5+G5+Bb5+Eb6:w');direction('pf',167,'octave-shift','down');direction('pf',168,'octave-shift','stop')
put('pf',168,'Bb3+C4+Eb4+G4:h Bb3+C4+Eb4+G4:h');dynamics('pf',168,'mf');direction('pf',168,'wedge','crescendo')
put('pf',169,' '.join(['A3+C4+F4:q']*4))
put('pf',170,tri('Ab3+Cb4+D4:q Cb4+D4+F4:q D4+F4+Ab4:q')+tri('F4+Ab4+Cb5:q Ab4+Cb5+D5:q Cb5+D5+F5:q'));direction('pf',170,'wedge','stop',16);dynamics('pf',170,'f',16)
for m,n in [(162,'Ab1+Ab2'),(164,'G1+G2'),(166,'G1+G2')]:put('pf',m,n+':w:ts',2);put('pf',m+1,n+':w:te',2)
put('pf',168,'F1+F2:w',2);put('pf',169,' '.join(['G1+G2:q']*4),2);put('pf',170,tri('Cb2+Cb3:q Cb2+Cb3:q Cb2+Cb3:q')*2,2)
pen_vocal('vo2',160,'B4:h E5:h',['し','だ'])
for m,s,ls in [(162,'Eb4:h D4:h',['ま','だ']),(163,'F4:h Eb4:h',['ま','だ']),(164,'G4:h F4:h',['こ','こ']),(165,'Bb4:h Eb4:h',['か','ら']),(166,'Db4:h Db5:h',['こ','ろ']),(167,'C5:h Bb4:h',['し','て']),(168,'Ab4:h Eb4:h',['み','せ']),(169,'B4:w',['ろ']),(170,'B4:h D5:h',['って','ねえ！'])]:pen_vocal('vo1',m,s,ls)
for p,s in [('v1','B5:h G5:h:se'),('v2','G5:h D5:h:se'),('va','D5:h B4:h:se')]:put(p,160,s)
for p,ns in [('v1','Ab5 A5 Bb5 B5 C6 Db6 D6 Eb6 E6 F6 F#6 G6'),('v2','Eb5 E5 F5 F#5 G5 Ab5 A5 Bb5 B5 C6 Db6 D6'),('va','Ab4 A4 Bb4 B4 C5 Db5 D5 Eb5 E5 F5 F#5 G5')]:
 ns=ns.split();es=[]
 for i in range(0,12,3):es+=tri(' '.join(n+':e' for n in ns[i:i+3]))
 for i in (0,6):es[i]['slur_start']=True;es[i+5]['slur_stop']=True
 put(p,161,es);direction(p,161,'wedge','crescendo')
for p,n,a,b,s,run,tail in [('v1','G6','Eb4','C5','Bb4','G5:s:ss Ab5:s A5:s:se','Bb5:q:ss F5:q Eb5:q:se Eb4:q:ss Bb4:q Eb5:q:se'),('v2','Eb6','C4','Ab4','G4','Eb5:s:ss E5:s F5:s:se','G5:q:ss D5:q C5:q:se Bb3:q:ss G4:q Bb4:q:se'),('va','G5','Ab3','Eb4','F4','B4:s:ss C5:s Db5:s:se','D5:q:ss Bb4:q G4:q:se G3:q:ss D4:q G4:q:se')]:
 put(p,162,n+':w:tr');direction(p,162,'wedge','stop');dynamics(p,162,'f');put(p,163,f'r:h {a}:q:ss {b}:q');dynamics(p,163,'mf',8)
 put(p,164,seq(f'{s}:h.:ts {s}:e:te:se')+tri(run));tokens=tail.split();put(p,165,tri(' '.join(tokens[:3]))+tri(' '.join(tokens[3:])))
for p in ('vc','cb'):
 for m in (160,161):pen_eighths(p,m,' '.join(['A2']*8))
 put(p,162,'Ab2:w:ts'+(':tr' if p=='vc' else ''));put(p,163,'Ab2:w:te'+(':tr' if p=='vc' else ''))
 for m in (164,166):put(p,m,'G2:w:ts');put(p,m+1,'G2:w:te')
 dynamics(p,164,'mf')
put('v1',166,'Db5:w');put('v1',167,'C5:q. Db5:e:ts Db5:h:te');put('v2',166,'Ab4:w');put('v2',167,'Ab4:h Bb4:h');put('va',166,'G4:w');put('va',167,'F4:w')
for p,a,b,run in [('v1','C5','C5','D5 F5 Ab5 Cb6 C6 Eb6'),('v2','G4','A4','Cb5 D5 F5 Ab5 Cb6 D6'),('va','Eb4','F4','F4 Ab4 Cb5 D5 F5 Ab5')]:
 put(p,168,' '.join([a+':q']*4));put(p,169,' '.join([b+':q']*4));ns=run.split();put(p,170,tri(' '.join(n+':q:tr' for n in ns[:3]))+tri(' '.join(n+':q:tr' for n in ns[3:])))
for p in ('vc','cb'):put(p,168,'F2:q F2:q F2:q F2:q');put(p,169,'G2:q G2:q G2:q G2:q');put(p,170,'Cb3:w:tr')
for p in ('v1','v2','va','vc','cb'):dynamics(p,168,'mp');direction(p,168,'wedge','crescendo');direction(p,170,'wedge','stop',16);dynamics(p,170,'f',16)
# ---- 结束：04_extend_170.py ----

# ---- 原录入段：04_extend_173.py ----
# Key-signature corrections at the five-flat change: the fifth flat is G-flat.
for p,m,st in [('pf',166,1),('pf',167,1),('pf',166,2),('pf',167,2),('va',166,1),('vc',166,1),('vc',167,1),('cb',166,1),('cb',167,1)]:
 data[p][m][st]=pen_shift(data[p][m][st],{f'G{o}':f'Gb{o}' for o in range(1,8)})
# PDF101 m171–173, seven-quarter metre.
SYSTEMS.add(171);TIME_CHANGES[171]=(7,4);TEMPOS[171]=134;REHEARSALS[171]='M'
def pen_fanfare(p,m,n):
 es=seq('r:q')+tri(' '.join([n+':s:acc']*3))+seq(f'{n}:e:acc:ts {n}:q:te:ts {n}:w:te');put(p,m,es)
for p,ns in [('fl',['Db6+F6','C6+Eb6','Db6+Fb6']),('tr1',['G5','F5','Gb5']),('tr23',['C5+Eb5','Bb4+D5','Bb4+Eb5']),('tb',['Db4+F4','C4+Eb4','Db4+Fb4'])]:
 for m,n in zip((171,172,173),ns):pen_fanfare(p,m,n)
 dynamics(p,171,'f',4)
for p,rows in [('ob',['F4 Bb4 C5 Bb5 F5','Bb5 D5 Eb5 D6 Bb5','Ab4 Db5 Eb5 Ab5 Fb5']),('cl',['G4 C5 D5 C6 G5','C6 E5 F5 E6 C6','Bb4 Eb5 F5 Bb5 Gb5']),('hn12',['C4 F4 G4 F5 C5','F5 A4 Bb4 A5 F5','Eb4 Ab4 Bb4 Eb5 Cb5']),('hn34',['C4 F4 G4 F5 C5','F5 A4 Bb4 A5 F5','Eb4 Ab4 Bb4 Eb5 Cb5'])]:
 for m,ns in zip((171,172,173),rows):put(p,m,'r:q r:q '+' '.join(n+':q:acc' for n in ns.split()))
 dynamics(p,171,'f',8)
for p in ('bs','bt','tu'):
 for m,n in [(171,'Gb2'),(172,'F2'),(173,'Bbb2')]:put(p,m,'r:q '+n+':w.:acc')
 dynamics(p,171,'f',4)
for p in ('bd','cy'):
 for m in (171,172,173):put(p,m,'r:q u:w.:ls')
 dynamics(p,171,'f',4)
for m,n in [(171,'Gb4'),(172,'Ab4'),(173,'A4')]:put('bells',m,'r:q '+n+':w.')
dynamics('bells',171,'ff',4)
put('pf',171,seq('r:q')+tri('F4+Bb4+Db5+F5:q:acc Eb4+Eb5:q:acc Db4+Db5:q:acc')+seq('C4+E4+G4+C5:q:acc C4+E4+G4+C5:q:acc Db4+F4+Ab4+Db5:q:acc Eb4+Gb4+Bb4+Eb5:q:acc'))
put('pf',172,seq('r:q')+tri('G4+C5+Eb5+G5:q:acc Eb4+G4+C5+Eb5:q:acc C4+Eb4+G4+C5:q:acc')+tri('Ab3+C4+Eb4+Ab4:q:acc G3+C4+Eb4+G4:q:acc Ab3+C4+Eb4+Ab4:q:acc')+tri('C4+Eb4+G4+C5:q:acc Eb4+G4+C5+Eb5:q:acc G4+C5+Eb5+G5:q:acc'))
put('pf',173,seq('r:q')+tri('Ab4+Db5+Fb5+Ab5:q:acc Gb4+Gb5:q:acc Fb4+Bbb4+Db5+Fb5:q:acc')+seq('Eb4+Gb4+Bbb4+Eb5:q:acc Eb4+Gb4+Bbb4+Eb5:q:acc Gb4+Bbb4+Db5+Fb5:q:acc Ab4+Db5+Fb5+Ab5:q:acc'))
for m,ns in [(171,['Gb1' if i%2==0 else 'Gb2' for i in range(21)]),(172,['Gb2','Gb1','Gb2']+['F1' if i%2==0 else 'F2' for i in range(18)]),(173,['F1','F2','F1']+['Bbb2' if i%2==0 else 'Bbb1' for i in range(18)])]:
 es=[]
 for i in range(0,21,3):es+=tri(' '.join(n+':e' for n in ns[i:i+3]))
 put('pf',m,es,2)
dynamics('pf',171,'ff');words('pf',171,'con pedale',0,2)
for m,ch in [(171,'Gbmaj7'),(172,'Fm9'),(173,'Amaj9')]:put('gt',m,'r:q slash:w.');direction('gt',m,'harmony',ch,4)
for p,rows in [('v1',[('C5','Eb5'),('G5','C6')]),('v2',[('Ab4','Bb4'),('Eb5','G5')]),('va',[('Eb4','Ab4'),('Bb4','F5')])]:
 for m,(a,b) in zip((171,172),rows):put(p,m,f'r:q {a}:h:tr:ts {a}:q:tr:te {b}:h.:tr')
 dynamics(p,171,'mf',4)
for p,a,b,c in [('v1','Db5','Fb5','Gb5'),('v2','Ab4','C5','Eb5'),('va','Gb4','Ab4','C5')]:put(p,173,f'r:q {a}:h:tr:ts {a}:q:tr:te {b}:h:tr {c}:q:tr:ts')
for p in ('vc','cb'):
 put(p,171,'r:q Gb2:h:tr:ts Gb2:w:tr:te:ts');put(p,172,'Gb2:e:te:tr r:e F2:h:tr:ts F2:w:tr:te:ts');put(p,173,'F2:e:te:tr r:e Bbb2:h:tr:ts Bbb2:w:tr:te:ts');dynamics(p,171,'mf',4)
# ---- 结束：04_extend_173.py ----

# ---- 原录入段：04_extend_178.py ----
# PDF102 m174–178.
SYSTEMS.add(174);TIME_CHANGES[175]=(4,4)
for p,n in [('fl','C6+Eb6'),('tr1','F5'),('tr23','Bb4+D5'),('tb','C4+Eb4')]:pen_fanfare(p,174,n)
for p,ns in [('ob','Fb5 Gb5 C5+C6 Ab4+Ab5 Eb5+Eb6'),('cl','Gb5 Ab5 D5+D6 Bb4+Bb5 F5+F6'),('hn12','Cb5 Db5 G4+G5 Eb4+Eb5 Bb4+Bb5'),('hn34','Cb5 Db5 G4+G5 Eb4+Eb5 Bb4+Bb5')]:put(p,174,'r:q r:q '+' '.join(n+':q:acc' for n in ns.split()))
put('bs',174,'r:q Db2+Db3:w.:acc')
for p in ('bt','tu'):put(p,174,'r:q Db2:w.:acc')
for p in ('bd','cy'):put(p,174,'r:q u:w.:ls')
put('bells',174,'r:q E5:w.');put('gt',174,'r:q slash:w.');direction('gt',174,'harmony','Dbm11',4)
put('pf',174,seq('r:q')+tri('Eb5+Ab5+C6+Eb6:q:acc C5+Eb5+Ab5+C6:q:acc Ab4+C5+Eb5+Ab5:q:acc')+tri('Gb4+Bb4+Db5+Gb5:q:acc Eb4+Eb5:q:acc Fb4+Fb5:q:acc')+tri('Ab4+C5+Eb5+Ab5:q:acc C5+C6:q:acc Eb5+Ab5+C6+Eb6:q:acc'))
ns=['Bbb2','Bbb1','Bbb2']+['Db2' if i%2==0 else 'Db3' for i in range(18)];es=[]
for i in range(0,21,3):es+=tri(' '.join(n+':e' for n in ns[i:i+3]))
put('pf',174,es,2)
put('pf',175,seq('F4+Ab4+Bb4+Db5:q')+tri('F4:e:ss Ab4:e Bb4:e')+tri('Db5:e F5:e Ab5:e')+tri('Bb5:e Db6:e F6:e'))
put('pf',175,'Gb1+Gb2:h Db3+F3+Bb3:h:ss',2);put('pf',176,'Ab5+Db6+Ab6:h F5+Bb5+F6:h:se');put('pf',176,'F3+Bb3+Db4:h Db3+F3+Bb3:h:se',2)
put('pf',177,'r:h F4+B4+C5+F5:h');put('pf',178,'r:h F5+B5+C6+F6:h')
for m in (177,178):put('pf',m,'Gb1+Gb2:h F3+B3+C4+F4:h',2)
for p,a,b,c in [('v1','Gb5','Ab5','C6'),('v2','Eb5','Fb5','Gb5'),('va','C5','Db5','Fb5')]:put(p,174,f'{a}:q:tr:te {b}:h:tr:ts {b}:q:tr:te {c}:h.:tr')
for p,ns,last in [('v1','F5 Gb5 Ab5 Bb5 C6 Db6 Eb6','F6:h.:se'),('v2','Ab4 Bb4 C5 Db5 Eb5 F5 Gb5','Ab5:h.:se'),('va','F4 Gb4 Ab4 Bb4 C5 Db5 Eb5','F5:h:se r:q')]:
 es=sept(' '.join(n+':s' for n in ns.split()));es[0]['slur_start']=True;put(p,175,es+seq(last))
put('vc',175,'Db4:h C4:h');put('cb',175,'Gb3:w:ts');put('cb',176,'Gb3:w:te')
for p,s in [('v1','Eb6:h Ab6:h'),('v2','F5:h Db6:h'),('va','Eb5:h Bb5:h'),('vc','Ab3:h Db3:h')]:put(p,176,s)
for p,n,run in [('v1','C5','Bb4 C5 D5 F5 G5 A5'),('v2','F4','D4 Eb4 F4 A4 Bb4 C5'),('va','C4','Bb3 C4 D4 F4 G4 A4')]:
 put(p,177,f'r:h {n}:h:tr:ts');ns=run.split();put(p,178,seq(n+':h:tr:te')+tri(' '.join(x+':e' for x in ns[:3]))+tri(' '.join(x+':e' for x in ns[3:])));dynamics(p,178,'f',8)
for p in ('vc','cb'):put(p,174,'Bbb2:e:tr:te r:e Db3:h:tr:ts Db3:w:tr:te')
put('vc',177,'F2+D3:w:ts');words('vc',177,'div.');put('vc',178,'F2+D3:h:te F2:q F2:q');words('vc',178,'unis.',8);dynamics('vc',178,'f',8)
put('cb',177,'F3:w:ts');put('cb',178,'F3:h:te F2:q F2:q');dynamics('cb',178,'f',8)
# ---- 结束：04_extend_178.py ----

# ---- 原录入段：04_extend_185.py ----
# Printed p102 (PDF103), manually reread from replacement p102.heic.
# m179–185 now complete. Written accidentals follow the replacement photograph.
SYSTEMS.update({179,182})
TIME_CHANGES.update({179:(6,4),180:(4,4),181:(6,4),183:(4,4)})
TEMPOS[179]=128;REHEARSALS[179]='N'
for p in ('bd','cy'):
 for m in (179,181):put(p,m,'u:w.:ls');dynamics(p,m,'f')
 put(p,183,'r:q u:q r:q u:q')
 put(p,184,tri('r:q u:q u:q')+tri('u:q u:q u:q'))
# m180,182,185 are full-bar rests in percussion.
for m,chords in {
 179:'Bb4+D5+Bb5 A4+A5 C5+Eb5+C6 Bb4+Bb5 C5+Eb5+C6 D5+F5+D6',
 180:'F5+Bb5+F6 Fb5+G5+Fb6 C5+G5+C6 D5+D6',
 181:'F5+Bb5+F6 Fb5+G5+Fb6 C5+F5+C6 D5+G5+D6 G4+D5+G5 F4+D5+F5',
 182:'G4+D5+G5 Bb4+D5+Bb5 A4+D5+A5 Bb4+D5+Bb5 C5+A5+C6 D5+Bb5+D6',
}.items():
 put('pf',m,' '.join(n+':q:acc' for n in chords.split()))
 put('pf',m,' '.join(['G1+G2:q:acc']*len(chords.split())),2)
put('pf',183,'Eb5+G5+C6+Eb6:q:acc r:q C5+Eb5+G5+C6:q:acc r:q')
put('pf',183,'Ab1+Ab2:q:acc Ab1+Ab2:q:acc r:q Ab1+Ab2:q:acc',2)
# Each listed pitch is one beat of three staccato eighth-note triplets.
for m,melody,harmony in [
 (179,'Bb5 A5 C6 Bb5 C6 D6','D5 C5 Eb5 D5 Eb5 F5'),
 (180,'F6 E6 C6 D6','Bb5 G5 F5 G5'),
 (181,'F6 E6 C6 D6 G5 F5','Bb5 G5 F5 G5 D5 C5'),
 (182,'G5 Bb5 A5 Bb5 C6 D6','D5 G5 F5 G5 Ab5 Bb5'),
]:
 for p,ns in [('v1',melody),('v2',harmony),('va',' '.join(n[:-1]+str(int(n[-1])-1) for n in melody.split()))]:
  es=[]
  for n in ns.split():es+=tri(' '.join([n+':e:st']*3))
  put(p,m,es)
for p in ('vc','cb'):
 put(p,179,seq('G2:q:st')+tri('G2:q:st G2:e')+seq('G2:q:st')+tri('G2:e G2:e G2:e')+seq('G2:q:st')+tri('G2:q:st G2:e'))
 put(p,180,(seq('G2:q:st')+tri('G2:q:st G2:e'))*2)
 put(p,181,(seq('G2:q:st')+tri('G2:q:st G2:e'))*3)
 low='D2' if p=='vc' else 'G2'
 put(p,182,(seq(low+':q:st')+tri(low+':q:st '+low+':e'))*2+seq('G2:q:st')+tri('G2:q:st G2:e'))
for p,a,b in [('v1','Eb6','C6'),('v2','C6','Ab5'),('va','Eb5','C5'),('vc','Ab2','Ab2'),('cb','Ab2','Ab2')]:
 put(p,183,f'{a}:q:acc r:q {b}:q:acc r:q');dynamics(p,183,'f')
 direction(p,182,'wedge','crescendo');direction(p,183,'wedge','stop')
# m184–185 reread as well. Piano uses G-flat, strings use F-sharp.
put('pf',184,tri('F5+A5+C6+F6:q:acc F5+F6:q:acc Gb5+Gb6:q:acc')+tri('G5+G6:q:acc G#5+G#6:q:acc A5+A6:q:acc'))
put('pf',184,tri('Ab1+Ab2:q:acc Ab1+Ab2:q:acc A1+A2:q:acc')+tri('Bb1+Bb2:q:acc A1+A2:q:acc D2+D3:q:acc'),2)
for p,ns in [('v1','F6 F6 F#6 G6 G#6 A6'),('v2','F5 F5 F#5 G5 G#5 A5'),('va','F4 F4 F#4 G4 G#4 A4')]:
 ns=ns.split();put(p,184,tri(' '.join(n+':q:acc:ten' for n in ns[:3]))+tri(' '.join(n+':q:acc:ten' for n in ns[3:])))
for p,last in [('vc','D2'),('cb','D3')]:put(p,184,tri('r:q Ab2:q:acc:ten A2:q:acc:ten')+tri(f'Bb2:q:acc:ten A2:q:acc:ten {last}:q:acc:ten'))
for p in ('v1','v2','va','vc','cb'):
 direction(p,184,'wedge','crescendo',0 if p in ('v1','v2','va') else Fraction(8,3))
 direction(p,184,'wedge','stop',Fraction(40,3));dynamics(p,184,'ff',Fraction(40,3))
# m185 is a full-bar rest for every part. Key change is at m186.
# ---- 结束：04_extend_185.py ----

# ---- 原录入段：04_extend_190.py ----
# PDF104 m186–190. Clear scan resumes; backing slashes retained as printed.
SYSTEMS.add(186);KEY_CHANGES[186]=-3;REHEARSALS[186]='O'
for m in (186,188):
 put('fl',m,seq('r:h r:q')+sept('G5:s:ss Ab5:s Bb5:s C6:s D6:s Eb6:s F6:s'))
 put('ob',m,pen_oct(data['fl'][m][1],-1));put('cl',m,seq('r:h r:q')+sept('A4:s:ss Bb4:s C5:s D5:s E5:s F5:s G5:s'))
 for p,n in [('fl','G6'),('ob','G5'),('cl','A5')]:
  put(p,m+1,n+':w:se');data[p][m+1][1][0]['trill']=True;dynamics(p,m,'f',12);words(p,m,'a2',12)
for p in ('hn12','hn34'):
 put(p,187,'D4:h:ss A4:h');dynamics(p,187,'f');words(p,187,'a2');put(p,188,'C5:h Bb4:h:ts')
 put(p,189,seq('Bb4:q:te A4:q:se')+tri('Bb4:q:ss C5:q D5:q:se'));put(p,190,'D5+F5:w:ss')
put('ti',186,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',186,'f')
for p in ('bd','cy'):put(p,186,'u:w:ls');dynamics(p,186,'f')
for m in (187,189):put('bells',m,'C5:w:ls');put('glock',m,'G4+G5:w')
for p in ('bells','glock'):dynamics(p,187,'f')
for m in range(186,191):put('pf',m,'slash:q slash:q slash:q slash:q')
direction('pf',186,'harmony','Cm9');direction('pf',190,'harmony','Abmaj7');words('pf',186,'Backing')
for m,s,ls in [(186,'Bb4:e. Bb4:s:ts Bb4:e:te Bb4:e:ts Bb4:e:te G4:q F4:e:ts',['だ','て','ー','に','ー','な','ん']),(187,'F4:e:te C5:q G4:e:ts G4:q:te r:q',['ー','ど','も','ー']),(188,'Bb4:e. Bb4:s:ts Bb4:e:te Bb4:e:ts Bb4:e:te C5:q G4:e:ts',['み','あ','ー','げ','ー','て','い']),(189,'G4:e:te F4:e Eb4:h r:q',['ー','ない','わ']),(190,'Bb4:e. Bb4:s:ts Bb4:e:te Bb4:e:ts Bb4:e:te G4:q C5:e:ts',['げ','ん','ー','か','ー','い','も'])]:pen_vocal('vo1',m,s,ls)
for p,n,run,a,last,run2,b,c in [('v1','D5','Eb5:s:ss D5:s G4:s F4:s:se','G4','D5','D5:s:ss Eb5:s F5:s G5:s:se','C5','Bb5'),('v2','Bb4','C5:s:ss Bb4:s Eb4:s D4:s:se','Eb4','Bb4','Bb4:s:ss C5:s D5:s Eb5:s:se','Ab4','G5'),('va','G4','G4:s:ss C4:s Bb3:s C4:s:se:ts','C4','G4','G4:s:ss Ab4:s Bb4:s C5:s:se','Eb4','Eb5')]:
 put(p,186,n+':w:ts');dynamics(p,186,'f');put(p,187,seq(n+':h.:te')+seq(run))
 put(p,188,f'{a}:q:ss'+(':te' if p=='va' else '')+f' {last}:h.:ts');put(p,189,seq(last+':h.:te:se')+seq(run2));put(p,190,f'{b}:q:ss {c}:h.:ts')
for m,ns in [(186,['C2+G2']*8),(187,['C2+G2']*6+['Eb2+Bb2']*2),(188,['C2+G2']*8),(189,['C3+G3']*6+['Bb2+F3']*2),(190,['Ab2+Eb3']*8)]:pen_eighths('vc',m,' '.join(ns))
for m,ns in [(186,['C3']*8),(187,['C3']*6+['Eb3']*2),(188,['C3']*8),(189,['C3']*6+['Bb2']*2),(190,['Ab2']*8)]:pen_eighths('cb',m,' '.join(ns))
for p in ('vc','cb'):dynamics(p,186,'f')
words('vc',186,'div.')
# ---- 结束：04_extend_190.py ----

# ---- 原录入段：04_extend_195.py ----
# PDF105 m191–195.
SYSTEMS.add(191)
put('fl',191,'Eb6:q.:ss F6:e:ts F6:q:te G6:q');put('fl',192,'Ab6:h C6:h:ts');put('fl',193,'C6:h:te B5:h:se');put('fl',195,'C6:q:acc G6:q:acc F6:q:acc Eb6:q:acc')
for m in (191,192,193,195):put('ob',m,pen_oct(data['fl'][m][1],-1))
for m in (191,192,193):put('glock',m,copy.deepcopy(data['ob'][m][1]))
put('cl',191,'F5:q.:ss G5:e:ts G5:q:te A5:q');put('cl',192,'Bb5:h D5:h:ts');put('cl',193,'D5:h:te C#5:h:se');put('cl',195,'D5:q:acc A5:q:acc G5:q:acc F5:q:acc')
for p in ('hn12','hn34'):
 put(p,191,'G4+G5:w:se');put(p,192,seq('r:q G4:q:ss')+tri('A4:q Bb4:q C5:q'));put(p,193,'D5:h A4:h');put(p,194,'G4:w:se')
put('bells',195,'C5:q:acc G4:q:acc F4:q:acc Eb4:q:acc')
for m in range(191,196):put('pf',m,'slash:q slash:q slash:q slash:q')
for m,ch in [(191,'Abmaj7'),(192,'Fm9'),(193,'Cm/G'),(194,'Am7b5'),(195,'Abmaj7')]:direction('pf',m,'harmony',ch)
direction('pf',193,'harmony','G7',8)
for m,s,ls in [(191,'C5:e:te Bb4:q G4:e:ts G4:e:te F4:q.',['ー','ぜ','ろ','ー','も']),(192,'Eb4:e. Eb4:s:ts Eb4:e:te Eb4:e:ts Eb4:e:te G4:q F4:e:ts',['ふ','み','ー','こ','ー','え','て']),(193,'F4:e:te Eb4:e Bb3:h.',['ー','ゆ','く']),(194,'Bb3:q G4:q F4:q Eb4:q',['あ','な','た','い']),(195,'D4:q C4:q Bb3:q Bb3:q',['ま','ま','で','な'])]:pen_vocal('vo1',m,s,ls)
for p,n,run,a,b,bar193,bar194,bar195 in [
('v1','Bb5','G5:s:ss F5:s Eb5:s D5:s:se','Eb5','F5','F5:e:te Eb5:e:st:se C5:q C5:e:st F5:e:st G5:e:st Bb5:e:st','C6:h.:ts:ss C6:e:te Bb5:s Ab5:s:se','G5:h:ss Eb6:h'),
('v2','G5','Eb5:s:ss D5:s Bb4:s G4:s:se','Bb4','C5','C5:e:te C5:e:st:se G4:q G4:e:st C5:e:st D5:e:st F5:e:st','G5:h.:ts:ss G5:e:te G5:s F5:s:se','Eb5:h:ss Bb5:h'),
('va','Eb5','C5:s:ss Bb4:s G4:s Eb4:s:se','Ab4','Bb4','Bb4:e:te G4:e:st:se D4:q D4:e:st G4:e:st C5:e:st D5:e:st','Eb5:h.:ts:ss Eb5:e:te D5:s C5:s:se','Bb4:h:ss G5:h')]:
 put(p,191,seq(n+':h.:te:se')+seq(run));put(p,192,f'{a}:h.:ts {a}:e:te {b}:e:ts:ss');put(p,193,bar193);put(p,194,bar194);put(p,195,bar195)
for m,ns in [(191,['Ab2+Eb3']*8),(192,['F2+C3']*7+['G2+D3']),(193,['G2+D3']*8),(194,['A2+Eb3']*8),(195,['Ab2+Eb3']*8)]:pen_eighths('vc',m,' '.join(ns))
for m,ns in [(191,['Ab2']*8),(192,['F2']*7+['G2']),(193,['G2']*8),(194,['A2']*8),(195,['Ab3']*8)]:pen_eighths('cb',m,' '.join(ns))
# ---- 结束：04_extend_195.py ----

# ---- 原录入段：04_extend_199.py ----
# PDF106 m196–199.
SYSTEMS.add(196)
put('fl',196,'D6:q:acc C6:q:acc:ts C6:e.:te D6:s:ss Eb6:s D6:s C6:s G5:s:se')
put('ob',196,'D5:q:acc C6:q:acc:ts C6:e.:te D6:s:ss Eb6:s D6:s C6:s G5:s:se')
put('cl',196,'E5:q:acc D5:q:acc:ts D5:e.:te E5:s:ss F5:s E5:s D5:s A4:s:se')
for p,n,n2 in [('fl','Eb5','G6'),('ob','Eb5','G5'),('cl','F4','A5')]:
 put(p,197,n+':h. r:q');data[p][197][1][0]['trill']=True;put(p,199,n2+':w');data[p][199][1][0]['trill']=True;dynamics(p,199,'f')
words('fl',199,'accel.')
for p in ('hn12','hn34'):
 put(p,198,'r:h r:q D4:q:acc');data[p][198][1][-1]['gliss_start']=True;words(p,198,'a2',12);words(p,198,'gliss.',12);dynamics(p,198,'ff',12)
 put(p,199,'D5:w:acc');data[p][199][1][0]['gliss_stop']=True
for p,ns in [('bs','G2 A2 B2 C3 D3 Eb3'),('tb','G3 A3 B3 C4 D4 Eb4'),('bt','G2 A2 B2 C3 D3 Eb3'),('tu','G1 A1 B1 C2 D2 Eb2'),('tr1','A5 A5 A5 A5 A5 A5'),('tr23','A4+A5 A4+A5 A4+A5 A4+A5 A4+A5 A4+A5')]:
 ns=ns.split();put(p,199,tri(' '.join(n+':q:acc' for n in ns[:3]))+tri(' '.join(n+':q:acc' for n in ns[3:])));dynamics(p,199,'f')
put('ti',198,'G2:w:tr');dynamics('ti',198,'mf')
for p,n in [('ti','G2'),('bd','u')]:put(p,199,tri(' '.join([n+':q']*3))*2);direction(p,199,'wedge','crescendo')
dynamics('bd',199,'mf')
put('hp',199,seq('r:h')+seq('G2:t:gr A2:t:gr B2:t:gr Cb3:t:gr D3:t:gr Eb3:t:gr F3:t:gr')+[{'forward':True,'dur':Fraction(8)}],2);data['hp'][199][2][-2]['gliss_start']=True;words('hp',199,'gliss.',8,2);dynamics('hp',199,'f',8,2)
for m in (196,197,198):put('pf',m,'slash:q slash:q slash:q slash:q')
direction('pf',196,'harmony','Fm9');direction('pf',198,'harmony','Gsus4')
put('pf',199,tri('G4+G5:q A4+A5:q B4+B5:q')+tri('C5+C6:q D5+D6:q Eb5+Eb6:q'));words('pf',199,'N.C.')
for m,s,ls in [(196,'C4:w',['に']),(197,'r:h r:q C4:q',['み']),(198,'D4:h D4:h',['て','た']),(199,'G4:w',['の？'])]:pen_vocal('vo1',m,s,ls)
for p,s,t,run,run2,longrun in [('v1','r:q G5:q:ss F5:q C5:q:se','G4:q:ss F4:q G4:q Eb5:q:se','D5 G4 C5 D5 G5 C5 D5 C5 D5 G5 D5 C5','G5 D5 A5 D5 B5 D5','C6 D6 Eb6'),('v2','r:q Eb5:q:ss C5:q G4:q:se','Eb4:q:ss Bb3:q Eb4:q C5:q:se','G4 D4 G4 C5 D5 G4 C5 G4 C5 D5 C5 G4','D5 G4 D5 G4 G5 G4','G5 B5 C6'),('va','r:q C5:q:ss G4:q F4:q:se','C4:q:ss Bb3:q C4:q G4:q:se','D4 G3 C4 D4 G4 C4 D4 C4 D4 G4 D4 C4','G4 D4 A4 D4 B4 D4','C5 D5 Eb5')]:
 data[p][195][1][-1]['slur_stop']=True;put(p,196,s);put(p,197,t);es=[];ns=run.split()
 for i in range(0,12,3):es+=tri(f'{ns[i]}:e:ss {ns[i+1]}:e {ns[i+2]}:e:se')
 put(p,198,es);direction(p,198,'wedge','crescendo');ns=run2.split();es=[]
 for i in range(0,6,2):pass
 # Two triplet groups, slurs pair the first and second, third and fourth, fifth and sixth notes.
 es=tri(' '.join(n+':e' for n in ns[:3]))+tri(' '.join(n+':e' for n in ns[3:]))
 for i in (0,2,4):es[i]['slur_start']=True;es[i+1]['slur_stop']=True
 es+=tri(' '.join(n+':q:acc' for n in longrun.split()));put(p,199,es)
for m in (196,197):pen_eighths('vc',m,' '.join(['F2+C3']*8));pen_eighths('cb',m,' '.join(['F3']*8))
put('vc',198,tri('D2:q D2:q D2:q')*2);put('cb',198,tri('G2:q G2:q G2:q')*2)
for p,last in [('vc','C2:q:acc D2:q:acc Eb2:q:acc'),('cb','C3:q:acc D3:q:acc Eb3:q:acc')]:put(p,199,tri('G2:q A2:q B2:q')+tri(last));direction(p,198,'wedge','crescendo')
# ---- 结束：04_extend_199.py ----

# ---- 原录入段：04_extend_204.py ----
# PDF107, m200–204, manually read.
SYSTEMS.add(200);TEMPOS[200]=132;REHEARSALS[200]='P'
for m,values in [(200,{'tr1':'D5','tr23':'F4+A4','tb':'Ab3+C4','bt':'Eb3','tu':'Ab2','ti':'C3','bd':'u','cy':'u','v1':'C6','v2':'G5','va':'Eb5','vc':'Ab2','cb':'Ab2'}),(202,{'tr1':'Eb5','tr23':'G4+C5','tb':'Bb3+D4','bt':'F3','tu':'G2','ti':'G2','bd':'u','cy':'u','v1':'D6','v2':'F5','va':'D5','vc':'G2','cb':'G2'})]:
 for p,n in values.items():put(p,m,f'{n}:e.:acc {n}:s:acc r:q r:h')
for p,a,b in [('tr1','C5','D5'),('tr23','Eb4+G4','F4+A4'),('tb','F3+Bb3','G3+C4'),('bt','D3','Eb3'),('tu','C3','C2'),('ti','C3','C3'),('bd','u','u'),('cy','u','u')]:
 put(p,203,f'r:e {a}:e r:e {a}:e r:e {b}:q.')
data['ti'][203][1][-1]['tremolo']=3
for p in ('ti','bd','cy'):dynamics(p,200,'f')
for p in ('ti','bd','v1','v2','va','vc','cb'):direction(p,200,'wedge','stop')
for p in ('v1','v2','va','vc','cb'):dynamics(p,200,'ff');dynamics(p,203,'f')
put('bells',201,'C5:w:ls');put('bells',203,'r:h C5:h:ls');dynamics('bells',201,'f')
put('hp',200,'C6:q r:q r:h');data['hp'][200][1][0]['gliss_stop']=True
for m,ch,rh,lh in [(200,'Abmaj7','G3+C4+Eb4+G4','Ab1+Ab2'),(202,'Gm11','F4+Bb4+C5+F5','G1+G2')]:
 put('pf',m,seq(f'{rh}:e.:acc {rh}:s:acc r:q C7:q')+[{'forward':True,'dur':Fraction(4)}]);words('pf',m,'gliss. ↓',8)
 put('pf',m,f'{lh}:e.:acc {lh}:s:acc r:q '+('r:h' if m==200 else 'r:e G2:e D3:e C3:e'),2);direction('pf',m,'harmony',ch)
put('pf',201,'r:h C4+Eb4+G4+C5:e. Eb4+G4+C5+Eb5:s:ts Eb4+G4+C5+Eb5:q:te');put('pf',201,'r:q r:e Ab2:e:ts Ab2:e:te Eb3:q Ab2:e',2)
put('pf',203,'r:e G3+Bb3+D4+G4:e:st r:e G3+Bb3+D4+G4:e:st r:e Bb3+D4+Eb4+G4:q.');put('pf',203,'r:e C2+C3:e:st r:e C2+C3:e:st r:e C2:e:ss G2:e C3:e:se',2)
direction('pf',203,'harmony','Gm7/C');direction('pf',203,'harmony','Cm9',10)
put('pf',204,'slash:q slash:q slash:q slash:e slash:e:ts');direction('pf',204,'harmony','Fm7');direction('pf',204,'harmony','G7',14)
for m,ls in [(200,['こ','れ','ー','が','ー','わ','た']),(202,['お','れ','ー','な','ー','い','ぺ']),(204,['と','き','ー','に','ー','け','ん'])]:pen_vocal('vo1',m,'C5:e. C5:s:ts C5:e:te Bb4:e:ts Bb4:e:te G4:q F4:e:ts',ls)
pen_vocal('vo1',201,'F4:e:te Bb4:q G4:e:ts G4:q:te r:q',['ー','し','の','ー']);pen_vocal('vo1',203,'F4:e:te D4:q E4:e:ts E4:q:te r:q',['ー','ン','よ','ー'])
for p,run,bar203,bar204 in [('v1','D5 E5 F5 G5 A5 Bb5 C6','r:e D5:e:st C5:e:st D5:e:st r:e Eb5:e:tr:ts Eb5:q:tr:te','Eb5:q. F5:e:ts F5:e:te D6:q Eb6:e:st'),('v2','F4 G4 A4 Bb4 C5 D5 Eb5','r:e Bb4:e:st F4:e:st Bb4:e:st r:e Bb4:e:tr:ts Bb4:q:tr:te','C5:q. D5:e:ts D5:e:te G5:q A5:e:st'),('va','E4 F4 G4 Ab4 B4 C5 D5','r:e G4:e:st D4:e:st G4:e:st r:e G4:e:tr:ts G4:q:tr:te',None)]:
 ns=run.split();es=seq('r:h r:e')+tri(' '.join(n+':s' for n in ns[:3]))+seq(' '.join(n+':s' for n in ns[3:]));es[2]['slur_start']=True;es[-1]['slur_stop']=True;put(p,201,es);put(p,203,bar203)
 if bar204:put(p,204,bar204)
for p in ('vc','cb'):put(p,201,'r:h r:e Ab2:e r:s Ab2:e.')
put('vc',203,'r:e C2+G2:e:st r:e C2+G2:e:st r:e C2+G2:e:ts C2+G2:q:te');put('cb',203,'r:e C3:e:st r:e C3:e:st r:e C3:e:ts C3:q:te')
# ---- 结束：04_extend_204.py ----

# ---- 原录入段：04_extend_210.py ----
# PDF108 m205–210.
SYSTEMS.add(205);REHEARSALS[208]='Q'
for p,ns in [('fl',['E5','G5','F5','Bb5','C6','Bb5','D6']),('ob',['E5','G5','F5','Bb5','C6','Bb5','D6']),('cl',['F4','Ab4','G4','C5','D5','C5','Eb5']),('glock',['E4','G4','F4','Bb4','C5','Bb4','D5'])]:
 a,b,c,d,e,f,g=ns;put(p,206,f'{a}:e.:ss {b}:s:ts {b}:e:te {c}:e:ts {c}:e:te {d}:q:se {b}:e:ts:ss');put(p,207,f'{b}:e:te {e}:q {f}:e:ts {f}:e:te {g}:q.:se');dynamics(p,206,'f');direction(p,206,'wedge','crescendo');direction(p,208,'wedge','stop')
for p,a,b,c,d,e in [('bs','F2+C3','G2+D3','Ab2+Eb3','Bb2+F3','C3+G3'),('tr1','B4','C5','D5','Eb5','F5'),('tr23','D4+F4','E4+G4','F4+A4','G4+C5','A4+D5'),('tb','Eb3+Ab3','F3+Bb3','G3+C4','Bb3+D4','C4+Eb4'),('bt','C3','D3','Eb3','F3','G3'),('tu','F1','G1','Ab1','Bb1','C2'),('vc','F2+C3','G2+D3','Ab2+Eb3','Bb2+F3','C2+G2'),('cb','F2','G2','Ab2','Bb2','C3')]:
 put(p,206,f'{a}:q.:ss {b}:e:ts {b}:q.:te {c}:e:ts');put(p,207,f'{c}:q.:te {d}:e:ts {d}:h:te:se');put(p,208,f'{e}:w');dynamics(p,206,'f');direction(p,206,'wedge','crescendo');direction(p,208,'wedge','stop');dynamics(p,208,'ff');direction(p,208,'wedge','diminuendo');direction(p,209,'wedge','stop')
for p in ('hn12','hn34'):
 put(p,206,'r:h r:q D4:q:acc');data[p][206][1][-1]['gliss_start']=True;words(p,206,'gliss.',12);dynamics(p,206,'f',12)
 put(p,207,'D5:h:acc C5:q:acc F5:q:acc');data[p][207][1][0]['gliss_stop']=True;direction(p,207,'wedge','crescendo')
 put(p,208,('D5+G5' if p=='hn12' else 'B4+G5')+':w');direction(p,208,'wedge','stop');dynamics(p,208,'ff');direction(p,208,'wedge','diminuendo');direction(p,209,'wedge','stop')
put('ti',207,'r:q r:e G2:e:tr:ts G2:h:tr:te');dynamics('ti',207,'f',6);put('ti',208,'C3:w:tr');dynamics('ti',208,'ff');direction('ti',208,'wedge','diminuendo');direction('ti',209,'wedge','stop')
for p,n in [('bd','u'),('cy','u'),('bells','C5')]:put(p,208,n+':w:ls');dynamics(p,208,'ff')
put('glock',208,'C4+C5:w');dynamics('glock',208,'ff')
put('hp',207,seq('r:h')+seq('G2:t:gr A2:t:gr B2:t:gr Cb3:t:gr D3:t:gr E3:t:gr F3:t:gr')+[{'forward':True,'dur':Fraction(8)}],2);data['hp'][207][2][-2]['gliss_start']=True;words('hp',207,'gliss.',8,2);dynamics('hp',207,'f',8,2)
put('hp',208,'C6:q r:q r:h');data['hp'][208][1][0]['gliss_stop']=True;dynamics('hp',208,'ff')
for m in (205,206):put('pf',m,'slash:q'+(':te' if m==205 else '')+' slash:e slash:e:ts slash:q:te slash:q')
put('pf',207,'slash:q slash:e slash:e:ts slash:h:te')
for m,ch,off in [(205,'Cm7',6),(206,'Fm7',0),(206,'Gm7',6),(207,'Abmaj7',0),(207,'Bbsus4',6),(208,'Cm9',0),(209,'Ebmaj7/Bb',0),(210,'Am7b5',0)]:direction('pf',m,'harmony',ch)
put('pf',208,seq('C4+Eb4+G4:q:ts')+tri('C4+Eb4+G4:e:te C5+C6:e D5+D6:e')+tri('Eb5+Eb6:q F5+F6:e:ts')+tri('F5+F6:e:te Eb5+Eb6:e D5+D6:e'));put('pf',208,'C2+C3:h Bb3+D4+Eb4+G4:h',2)
put('pf',209,'D5+G5+Bb5+D6:q Bb4+Bb5:q G4+Bb4+D5+G5:q F4+F5:q');put('pf',209,'G3+Bb3+D4+F4:h Bb1+Bb2:h',2)
put('pf',210,'G4+C5+Eb5+G5:w');put('pf',210,'A1+A2:h G3+C4+Eb4:h',2)
# put replaces directions, so attach chord labels after populating the notes.
for m,ch in [(208,'Cm9'),(209,'Ebmaj7/Bb'),(210,'Am7b5')]:direction('pf',m,'harmony',ch)
dynamics('pf',208,'ff');direction('pf',209,'wedge','diminuendo');direction('pf',210,'wedge','stop');dynamics('pf',210,'f');direction('pf',210,'wedge','diminuendo')
pen_vocal('vo1',205,'F4:e:te B4:q C5:e:ts C5:q:te r:q',['ー','よ','り','ー'])
pen_vocal('vo1',206,'Eb4:e. G4:s:ts G4:e:te F4:e:ts F4:e:te Bb4:q G4:e:ts',['か','た','ー','な','ー','よ','り'])
pen_vocal('vo1',207,'G4:e:te C5:q Bb4:e:ts Bb4:e:te D5:q.',['ー','も','つ','ー','よ'])
pen_vocal('vo1',208,'C5:w:ts',['く']);pen_vocal('vo1',209,'C5:w:te',['ー'])
for p,a,b in [('v1','F6','G6'),('v2','D6','Eb6')]:put(p,205,f'r:e {a}:e:st r:e {b}:e:ts {b}:q:te r:q')
put('v1',206,'C5:q:tr Eb5:q:tr G5:q:tr C6:q:tr');put('v1',207,'Bb5:q.:tr F6:e:tr:ts F6:h:tr:te')
put('v2',206,'G4:q:tr Bb4:q:tr D5:q:tr G5:q:tr:ts');put('v2',207,'G5:q.:tr:te Bb5:e:tr:ts Bb5:h:tr:te')
put('va',206,'E4:q:tr G4:q:tr C5:q.:tr D5:e:tr:ts');put('va',207,'D5:q.:tr:te F5:e:tr:ts F5:h:tr:te')
for p,high,run,bar209,bar210 in [('v1','G6','G6 F6 Eb6 D6 C6 Bb5 Ab5','G5:h.:ss D5:q:se',tri('Eb5:q:ss C5:q C6:q')+seq('Bb5:h:se')),('v2','C6','C6 Bb5 Ab5 F5 Eb5 D5 C5','D5:h.:ss Bb4:q:se',tri('C5:q:ss G4:q G5:q')+seq('G5:h:se')),('va','G5','G5 F5 Eb5 D5 C5 Bb4 Ab4','G4:h.:ss G4:e:se r:e',tri('A4:q:ss E4:q E5:q')+seq('D5:h:se'))]:
 ns=run.split();es=seq(f'{high}:h:ts:ss {high}:e:te')+tri(' '.join(n+':s' for n in ns[:3]))+seq(' '.join(n+':s' for n in ns[3:]));es[-1]['slur_stop']=True;put(p,208,es);put(p,209,bar209);put(p,210,bar210);direction(p,206,'wedge','crescendo');direction(p,208,'wedge','stop');dynamics(p,208,'ff');direction(p,208,'wedge','diminuendo');direction(p,210,'wedge','stop')
# Cello tremolos, as printed, on both sustained and eighth-note attacks.
for m in (206,207):
 for e in data['vc'][m][1]:
  if e.get('pitch'):e['tremolo']=3
for m,n in [(209,'Bb2+F3'),(210,'A2+Eb3')]:put('vc',m,n+':w')
for m,n in [(209,'Bb2'),(210,'A2')]:put('cb',m,n+':w')
for p in ('vc','cb'):
 # The string diminuendo extends across bar 209.
 data[p][209][1]=[e for e in data[p][209][1] if not ('direction' in e)]
 direction(p,210,'wedge','stop')
# ---- 结束：04_extend_210.py ----

# ---- 原录入段：04_extend_227.py ----
# PDF109, m211–227; condensed staves and explicit 3-bar rest at m217–219.
SYSTEMS.update({211,221});TIME_CHANGES.update({212:(2,4),213:(4,4),216:(3,4),217:(4,4)});TEMPOS[216]=73;REHEARSALS[217]='R'
# Correct event-field names for the tremolos entered in the previous page.
data['ti'][203][1][-1]['trem']=3
for m in (206,207):
 for e in data['vc'][m][1]:
  if e.get('pitch'):e['trem']=3
put('pf',211,'C4+D4+Eb4+G4:h Bb3+D4+F4:h');put('pf',211,'Ab2+Ab3:h Bb2+F3:h',2);dynamics('pf',211,'mf');direction('pf',211,'wedge','stop');direction('pf',211,'harmony','Abmaj7');direction('pf',211,'harmony','Bb',8)
put('ti',213,'C3:s:gr C3:s:gr C3:q r:q r:h');dynamics('ti',213,'f')
for p,n in [('bd','u'),('cy','u'),('bells','C5')]:put(p,213,n+':w:ls');dynamics(p,213,'ff')
for p,n,st in [('pf','Bb3+D4+Eb4+G4',1),('pf','C1+C2',2),('v1','D5',1),('v2','G4',1),('va','F4',1),('vc','C2',1),('cb','C3',1)]:
 for m in range(213,217):
  flags=(':tr' if p!='pf' else '')+(':acc' if p!='pf' and m==213 else '')+(':te' if m>213 else '')+(':ts' if m<216 else '')
  put(p,m,n+(':'+('h.' if m==216 else 'w'))+flags,st)
 if st==1:dynamics(p,213,'ff');direction(p,213,'wedge','diminuendo');direction(p,217,'wedge','stop')
 if p!='pf':dynamics(p,216,'p')
for p,run,last in [('v1','C6:q:ss G5:q C6:q:se','D6:q:ten F6:q:ten'),('v2','G5:q:ss C5:q G5:q:se','Bb5:q:ten Bb5:q:ten'),('va','E5:q:ss Bb4:q E5:q:se','F5:q:ten F5:q:ten')]:put(p,211,tri(run)+seq(last));direction(p,211,'wedge','crescendo');direction(p,212,'wedge','stop')
put('vc',211,'Ab2+Eb3:h Bb2+F3:h');put('cb',211,'Ab2:h Bb2:h')
for p in ('vc','cb'):direction(p,211,'wedge','crescendo');direction(p,212,'wedge','stop')
for p,n in [('v1','B5'),('v2','D5'),('va','B4')]:put(p,220,'r:h '+n+':h');dynamics(p,220,'p',8)
put('vc',220,seq('r:h')+[{'clef':'C4'}]+seq('E4:h'));dynamics('vc',220,'p',8)
put('glock',221,'E4+E5:h D4+D5:q. C4+C5:e');dynamics('glock',221,'p');put('glock',222,'A3+A4:w');put('glock',223,'D5:h C5:h:ls');put('glock',226,'r:e D4:e E4:e A4:e D5:e G5:q.');dynamics('glock',226,'p',2)
for m,rh in [(221,'E4+A4+D5:h D4+G4+C5:h'),(222,'A4+B4+E5:w'),(223,'G4+D5+G5:h A4+D5+E5:h'),(224,'D5+E5+B5:w'),(225,'C5+E5+A5:q.:ss D5:e E5:h:se'),(226,'G4+A4+D5:h.:ss A5:q'),(227,'A4+D5+G5:h G4+A4+D5:h')]:put('pf',m,rh)
data['pf'][224][1][0]['arpeggiate']=True;dynamics('pf',221,'p')
for m in range(221,225):put('pf',m,'F2+F3:w'+(':ts' if m%2 else ':te'),2)
put('pf',225,[{'clef':'G2'}]+seq('F3:e:ss C4:e G4:e A4:e:ts A4:h:te:ts'),2);put('pf',226,'A4:w:te:se',2)
put('pf',227,[{'clef':'F4'}]+seq('A2:e:ss E3:e A3:e B3:e C4:h:ts'),2)
for p,bar221,run,last,bar223,bar224 in [('v1','r:q E6:h:ss D6:q:ts','D6:e:te G6:e C6:e','B5:h.:se','r:h E5:h:ss','D5:w:se'),('v2','r:q A5:h:ss G5:q:ts','G5:e:te D6:e E5:e','D5:h.:se','r:h C5:h:ss','B4:h A4:h:se'),('va','r:q G5:h:ss E5:q:ts','E5:e:te B5:e D5:e','C5:h.:se','r:h B4:h:ss','A4:q E4:h.:se')]:
 put(p,221,bar221);put(p,222,tri(run)+seq(last));put(p,223,bar223);put(p,224,bar224)
put('vc',221,'r:q F4:h:ss B4:q:se');put('vc',222,'r:e C5:e:ss A4:h.:se');put('vc',223,[{'clef':'F4'}]+seq('r:h A3:h:ss'));put('vc',224,'C4:h B3:h:se')
# ---- 结束：04_extend_227.py ----

# ---- 原录入段：04_extend_240.py ----
# PDF110, first two systems m228–240.
SYSTEMS.update({228,234});TIME_CHANGES.update({235:(5,4),236:(4,4)})
put('pf',228,'C5:h.:se B4:q');put('pf',228,'C4:w:te:se',2)
put('pf',229,'E4+C5:q:ss B4:e C5:e B4:q G4:q')
put('pf',230,'A3+D4+G4:q. D4:e:ts D4:q:te C4:s D4:s C4:e:se')
put('pf',231,'G3+A3:h.:ss D4+G4:q:se')
put('pf',232,'D4+G4:q. D4+G4:e:ts D4+G4:q:te B4:s:ss C5:s D5:e')
put('pf',233,'G4+A4+E5:q. D5:e:ts D5:q.:te B4:e:se')
for m,s in [(229,'F2:e:ss C3:e F3:e A3:e:ts A3:h:te:se'),(230,'F2:e:ss C3:e F3:e A3:e:ts A3:h:te:se'),(231,'A2:e:ss E3:e A3:e B3:e:ts B3:h:te:se'),(232,'A2:e:ss E3:e A3:e B3:e:ts B3:h:te:se'),(233,'F2:e:ss C3:e G3:e A3:e:ts A3:h:te:se')]:put('pf',m,s,2)
for p,ss in [('v1',{229:'r:q D6:h:ss C6:q:ts',230:'C6:q:te:se B5:h:ss A5:q:ts',231:'A5:q:te G5:h.:ts',232:'G5:h:te D5:h:se',233:'E5:q.:ss D5:e:ts D5:h:te:se'}),('v2',{229:'r:q A5:h.:ts',230:'A5:q:te D5:h:ss E5:q:ts',231:'E5:w:te:se',232:'D5:h:ss B4:h:se',233:'C5:w'}),('va',{229:'r:q E5:h:ss G5:q:ts',230:'G5:h.:te:se B4:q:ts:ss',231:'B4:q:te C5:h.:se',232:'G4:h:ss A4:h:se',233:'A4:h:ss B4:h:se'}),('vc',{229:'F3:w:ts',230:'F3:w:te',231:'A2:w:ts',232:'A2:h:te G3:q:ss A3:q:se',233:'F3:w'})]:
 for m,s in ss.items():put(p,m,s)
 dynamics(p,229,'p',4 if p!='vc' else 0)
put('pf',234,'E4+C5:q.:ss E4+B4:e:ts E4+B4:q:te:se C5:s:ss D5:s E5:e:se');put('pf',234,'F2:e:ss C3:e F3:e A3:e:ts A3:h:te:se',2)
put('pf',235,'D5+E5+G5:h:ts D5+E5+G5:h.:te');put('pf',235,'G3+D4:h:ts G3+D4:h.:te',2)
for st in (1,2):data['pf'][235][st][0]['arpeggiate']=True
put('glock',235,'G4:w:ls r:q');dynamics('glock',235,'p')
for m,ch in [(236,'Ebadd9'),(237,'Bbadd9'),(238,'Cm7'),(239,'Eb9'),(240,'Abmaj7')]:put('pf',m,'slash:q slash:q slash:q slash:q');direction('pf',m,'harmony',ch)
words('pf',236,'Backing')
for m,s,ls in [(236,'C5:q C5:q Bb4:q G4:q',['ま','く','を','お']),(237,'F4:q Bb4:q G4:h',['ろ','そ','う']),(238,'C5:q C5:q Bb4:q G4:q',['い','つ','か','ぶ']),(239,'F4:q Eb4:q Eb4:q r:e C4:e',['た','い','で','あ']),(240,'Eb4:q. Bb4:e:ts Bb4:h:te',['え','る','ー'])]:pen_vocal('vo1',m,s,ls)
for p,n,n2 in [('v1','C5','G5'),('v2','G4','D5'),('va','E4','C5'),('vc','F2','G3+D4')]:put(p,234,n+':w');put(p,235,n2+':w:tr r:q')
words('vc',235,'div.');words('vc',236,'unis.')
for p,ss in [('v1',{236:'F5:w:ts',237:'F5:q:te E5:q:ss D5:q E5:q:se',238:'Bb5:w:ts',239:'Bb5:h:te C6:q:ss Bb5:e G5:e:se',240:'F5:h E5:h'}),('v2',{236:'Bb4:w:ts',237:'Bb4:h.:te C5:q',238:'G5:w:ts',239:'G5:h.:te:ss G5:e E5:e:se',240:'Bb4:h C5:h'}),('va',{236:'E4:w',237:'F4:h. G4:q',238:'G4:h E5:h:ts',239:'E5:q:te F5:q:ss Bb4:q. Eb4:e:se',240:'Eb4:h Ab4:h'}),('vc',{236:'Eb3:w',237:'Bb2:w',238:'C3:w',239:'Eb3:w',240:'Ab3:q.:ss G3:e Ab3:e Bb3:e C4:q:se'})]:
 for m,s in ss.items():put(p,m,s)
 dynamics(p,236,'mp')
words('vc',236,'unis.')
put('cb',240,'Ab3:w');dynamics('cb',240,'mp')
# ---- 结束：04_extend_240.py ----

# ---- 原录入段：04_extend_247.py ----
# PDF110 final system, m241–247. PDF111 is an illustration, not score.
SYSTEMS.add(241);FINAL_BAR=247
put('pf',241,'slash:q slash:q slash:q slash:q');direction('pf',241,'harmony','Fm7b5/Bb')
for m,ch,rh,a in [(242,'Ebadd9','Bb3+F4+G4:q.:ss F4:e:ts F4:e:te G4:q.:se','Bb3'),(243,'Abm/Eb','Cb4+Eb4+Ab4:q.:ss Eb4:e:ts Eb4:e:te Ab4:q.:se','Cb4'),(244,'Ebadd9','Bb3+F4+G4:q.:ss F4:e:ts F4:e:te G4:q.:se','Bb3')]:
 put('pf',m,rh);put('pf',m,f'Eb3:e:ss {a}:e Eb4:h.:se',2);direction('pf',m,'harmony',ch)
put('pf',245,'Cb4+Eb4+Ab4:q.:ss Ab4:e E5:e Cb4:e F5:q:ts');put('pf',245,'Eb3:e:ss Cb4:e Eb4:h.:ts',2);direction('pf',245,'harmony','Abm/Eb')
put('pf',246,'F5:h:te:se Bb4+F5+G5:h:ts');data['pf'][246][1][-1]['arpeggiate']=True
put('pf',246,'Eb4:h:te:se Eb3:h:ts',2);data['pf'][246][2][-1]['arpeggiate']=True;direction('pf',246,'harmony','Ebadd9',8)
put('pf',247,'Bb4+F5+G5:w:te');put('pf',247,'Eb3:w:te',2)
put('v1',241,'A5:q.:ss Cb6:e Bb5:h:se');put('v2',241,'Eb5:h F5:h');put('va',241,'B4:h E5:h');put('vc',241,'B3:h F3:h');put('cb',241,'Bb3:w')
for p,notes,last in [('v1',['E5','E5','Bb5'],'Bb5'),('v2',['D5','B4','F5'],'E5'),('va',['Bb4','Ab4','E5'],'D5'),('vc',['G4','F4','G4'],'Eb4')]:
 for m,n in zip(range(242,245),notes):put(p,m,f'r:q r:e {n}:e:tr:ts {n}:h:tr:te')
 dynamics(p,242,'pp',6);put(p,246,f'r:h {last}:h:tr:ts');put(p,247,f'{last}:w:tr:te');dynamics(p,246,'ppp',8);direction(p,246,'wedge','diminuendo',8);direction(p,247,'wedge','stop',16)
# ---- 结束：04_extend_247.py ----

# ---- 原录入段：04_proof_200_247.py ----
# Bounded second pass against PDF107–110: key-signature accidentals.
# All DSL pitches are explicit, so flats from the signature must also be encoded.
for p,m,table in [
 ('vo1',203,{'E4':'Eb4'}),
 ('v1',201,{'E5':'Eb5'}),('va',201,{'E4':'Eb4'}),
 ('fl',206,{'E5':'Eb5'}),('ob',206,{'E5':'Eb5'}),('glock',206,{'E4':'Eb4'}),
 ('cl',206,{'Ab4':'A4'}),('cl',207,{'Ab4':'A4','Eb5':'E5'}),
 ('tr1',206,{'B4':'Bb4'}),('hn34',208,{'B4':'Bb4'}),
 ('va',206,{'E4':'Eb4'}),('va',210,{'E4':'Eb4','E5':'Eb5'}),('va',211,{'E5':'Eb5'}),
 ('pf',235,{'E5':'Eb5'}),('va',236,{'E4':'Eb4'}),
 ('v1',237,{'E5':'Eb5'}),('v1',240,{'E5':'Eb5'}),('v2',239,{'E5':'Eb5'}),
 ('v1',241,{'A5':'Ab5'}),('v1',242,{'E5':'Eb5'}),('v1',243,{'E5':'Eb5'}),
 ('va',244,{'E5':'Eb5'}),('v2',246,{'E5':'Eb5'}),('v2',247,{'E5':'Eb5'}),('pf',245,{'E5':'Eb5'})]:
 for e in data[p][m][1]:
  if e.get('pitch'):e['pitch']='+'.join(table.get(n,n) for n in e['pitch'].split('+'))
# ---- 结束：04_proof_200_247.py ----

# ---- 2026-12-02 full fourth-score reproof ----
# PDF83–110: explicit accidentals, chord inner voices, and preserved user edits.
# The fifth flat begins at m166; a further change to SIX flats occurs at m171.
KEY_CHANGES[171]=-6
for p,m,st,table in [
 ('fl',58,1,{'Bb5': 'C6', 'G5': 'A5'}),
 ('bs',65,1,{'B1': 'Bb1'}),
 ('bs',66,1,{'B1': 'Bb1'}),
 ('tu',65,1,{'B1': 'Bb1'}),
 ('tu',66,1,{'B1': 'Bb1'}),
 ('vc',65,1,{'B2': 'Bb2'}),
 ('vc',66,1,{'B2': 'Bb2'}),
 ('cb',65,1,{'B2': 'Bb2'}),
 ('cb',66,1,{'B2': 'Bb2'}),
 ('pf',76,1,{'E5': 'Eb5', 'E6': 'Eb6'}),
 ('pf',78,2,{'B1': 'Bb1', 'B2': 'Bb2'}),
 ('pf',79,2,{'B1': 'Bb1', 'B2': 'Bb2'}),
 ('vc',78,1,{'B2': 'Bb2'}),
 ('vc',79,1,{'B2': 'Bb2'}),
 ('cb',78,1,{'B2': 'Bb2'}),
 ('cb',79,1,{'B2': 'Bb2'}),
 ('pf',87,1,{'C6': 'Bb5'}),
 ('pf',104,1,{'B3': 'Bb3', 'B4': 'Bb4'}),
 ('pf',105,1,{'B5': 'Bb5'}),
 ('v1',106,1,{'B5': 'Bb5'}),
 ('ti',131,1,{'B2': 'Bb2'}),
 ('pf',152,1,{'A5': 'Ab5', 'Bb5': 'B5', 'Bb6': 'Ab6'}),
 ('pf',171,1,{'E4': 'F4', 'G4': 'Ab4'}),
 ('v2',173,1,{'C5': 'Cb5'}),
 ('va',173,1,{'C5': 'Cb5'}),
 ('va',174,1,{'C5': 'Cb5'}),
 ('fl',174,1,{'C6': 'Cb6'}),
 ('ob',174,1,{'C5': 'Cb5', 'C6': 'Cb6'}),
 ('cl',174,1,{'D5': 'Db5', 'D6': 'Db6'}),
 ('hn12',174,1,{'G4': 'Gb4', 'G5': 'Gb5'}),
 ('hn34',174,1,{'G4': 'Gb4', 'G5': 'Gb5'}),
 ('tr23',174,1,{'D5': 'Db5'}),
 ('tb',174,1,{'C4': 'Cb4'}),
 ('pf',174,1,{'C5': 'Cb5', 'C6': 'Cb6'}),
 ('v1',174,1,{'C6': 'Cb6'}),
 ('pf',177,1,{'B4': 'Bb4', 'B5': 'Bb5'}),
 ('pf',178,1,{'B4': 'Bb4', 'B5': 'Bb5'}),
 ('pf',177,2,{'B3': 'Bb3'}),
 ('pf',178,2,{'B3': 'Bb3'}),
 ('va',238,1,{'E5': 'Eb5'}),
 ('va',239,1,{'E5': 'Eb5'}),
 ('va',241,1,{'E5': 'Eb5'}),
]:
 data[p][m][st]=pen_shift(data[p][m][st],table)
# Only the two final chords change here, not the A5 in the preceding held chord.
for e in data['pf'][115][1]:
 if e.get('pitch') in {'A5+C#6':'G5+F#6','Bb5+D6':'A5+G6'}:
  e['pitch']={'A5+C#6':'G5+F#6','Bb5+D6':'A5+G6'}[e['pitch']]
# ---- end full fourth-score reproof ----


# User-verified vocal edits and piano edits from native score, 2026-12-03.
for _pid,_bar,_old,_new in [('vo1',169,'B4','A4'),('vo1',187,'C5','Bb4'),('vo1',193,'Bb3','C4'),('vo1',194,'Bb3','C4'),('pf',235,'Eb5','C5')]:
    for _ev in data[_pid][_bar][1]:
        if 'pitch' in _ev:_ev['pitch']='+'.join(_new if _n==_old else _n for _n in _ev['pitch'].split('+'))

# PDF108, m208: Cm9 has Bb3-D4-Eb4-G4, including its tied continuation.
for _ev in data['pf'][208][1][:2]:
    assert _ev['pitch']=='C4+Eb4+G4'
    _ev['pitch']='Bb3+D4+Eb4+G4'

if __name__=='__main__':save_score(OUT/'04_pen-chikara-katana.musicxml')
