"""Transcribe スーパー スタァ スペクタクル from PDF 151–198 and the singers' revision."""
from pathlib import Path

from sss_vocal_revision import load_revision
import round2_instruments

exec((Path(__file__).with_name('musicxml_core.py')).read_text())
ROOT = Path(__file__).resolve().parents[2]
TITLE = 'スーパー スタァ スペクタクル'
CREATORS = [('lyricist', 'Kanata NAKAMURA'), ('composer', 'Tatsuya KATO'),
            ('arranger', 'Tatsuya KATO'), ('orchestrator', 'Ryunosuke KASAI')]
SONG_ID = 6
BASE_KEY = 2
N = 272
# First measure of each source page. The four condensed pages have two systems.
PAGE_START = [1,9,22,33,38,43,53,57,63,71,77,82,87,91,96,101,105,109,113,117,
              121,127,133,137,142,147,151,156,160,164,169,174,179,184,190,195,
              208,213,218,223,228,233,238,243,248,253,258,264]
SYSTEMS = set(PAGE_START) | {16,28,48,67,202}
TIME_CHANGES = {1:(4,4),41:(2,4),42:(4,4),95:(2,4),96:(4,4),137:(2,4),138:(4,4)}
KEY_CHANGES = {1:2,42:3,59:0,82:3,96:1,109:-2,163:1}
TEMPOS = {1:83,22:87.5,42:125,94:122,108:140,163:142,195:140,197:130,199:140}
REHEARSALS = dict(zip([1,9,22,30,42,51,59,63,71,82,86,96,109,125,133,139,147,151,
                       163,171,179,187,195,208,216,224,232,240,248,256,264],
                      list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')+['AA','BB','CC','DD','EE']))
PARTS = []
def part(pid, name, short, clefs=('G2',), key=2, program=1, transpose=None):
    PARTS.append((pid,name,short,clefs,key,program,transpose))

part('pic','Piccolo','Picc.',program=73,transpose=(0,0,1))
part('fl','Flute','Fl.',program=74)
part('ob','Oboe 1, 2','Ob.1,2',program=69)
part('cl','Clarinet 1, 2 in B♭','Cl.1,2',key=4,program=72,transpose=(-1,-2,0))
part('bs','Bassoon 1, 2','Bsn.1,2',('F4',),program=71)
for pid, nos in [('hn12','1,2'),('hn34','3,4')]:
    part(pid,'Horn '+nos+' in F','Hrn.'+nos,key=3,program=61,transpose=(-4,-7,0))
for pid, nos in [('tr1','1'),('tr23','2,3')]:
    part(pid,'Trumpet '+nos+' in B♭','Trp.'+nos,key=4,program=57,transpose=(-1,-2,0))
part('tb','Trombone 1, 2','Trb.1,2',('F4',),program=58)
part('bt','Bass Trombone','B.Trb.',('F4',),program=58)
part('tu','Tuba','Tub.',('F4',),program=59)
part('ti','Timpani','Timp.',('F4',),key=0,program=48)
part('bd','Bass Drum / Wind Chimes / Triangle / Tam-tam','B.D.',('percussion',),None,117)
part('cy','Suspended Cymbal / Crash Cymbals','S.Cym.',('percussion',),None,120)
part('tam','Tam-tam / Tambourine / Glockenspiel','T-tam',('percussion',),None,118)
part('bells','Tubular Bells','T.Bells',program=15)
part('hp','Harp','Hp.',('G2','F4'),program=47)
part('pf','Piano','Pf.',('G2','F4'))
part('gt','Electric Guitar','E.Gt.',program=30,transpose=(0,0,-1))
part('vo1','愛城華恋','華恋',program=54)
part('vo2','神楽ひかり','ひかり',program=54)
part('v1','Violin I','Vln.I',program=49)
part('v2','Violin II','Vln.II',program=49)
part('va','Viola','Vla.',('C3',),program=49)
part('vc','Violoncello','Vc.',('F4',),program=49)
part('cb','Contrabass','Cb.',('F4',),program=49,transpose=(0,0,-1))
ORCHESTRA = PARTS.copy()
GROUP_START = {0:('Woodwinds',1),5:('Brass',2),12:('Percussion',3),20:('Vocals',4),22:('Strings',5)}
GROUP_END = {4:1,11:2,16:3,21:4,26:5}
round2_instruments.CHANGES[6] = {'tam':{1:'tam-tam'}}
PERCUSSION_MIDI = {'bd':36, 'cy':57, 'tam':52}
data = {p[0]:{m:{st:[] for st in range(1,len(p[3])+1)} for m in range(1,N+1)} for p in PARTS}

def bars(pid, start, text, staff=1):
    """Each vertical bar advances exactly one printed measure."""
    for m, notes in enumerate(text.split('|'),start):
        put(pid,m,notes.strip(),staff)

# PDF 151, A. Only the strings enter. Cello changes to tenor just before m4.
bars('v1',1,'F#5:w:ts | F#5:w:te:ts | F#5:w:te:ts | F#5:w:te | G5:w:ts | G5:w:te | F#5:h E5:h:ts | E5:w:te')
bars('v2',2,'E5:w:ts | E5:w:te:ts | E5:w:te | D5:w:ts | D5:w:te:ts | D5:w:te | C#5:w')
bars('va',3,'D5:h C#5:h:ts | C#5:h:te B4:h | C#5:w:ts | C#5:h:te B4:h:ts | B4:w:te:ts | B4:w:te')
bars('vc',4,'r:h B4:h:ts | B4:h:te A4:h | G4:w:ts | G4:w:te:ts | G4:w:te')
data['vc'][4][1].insert(0,{'clef':'C4','dur':0})
data['vc'][8][1].append({'clef':'F4','dur':0})
for pid, first, offset in [('v1',1,0),('v2',2,0),('va',3,0),('vc',4,8)]:
    dynamics(pid,first,'p',offset)
    wedge(pid,first,'crescendo',offset+1)
    wedge(pid,4,'stop',16)
    dynamics(pid,5,'mf')
    wedge(pid,7,'diminuendo')
    wedge(pid,8,'stop',16)

# PDF 152, B, mm9–15.
bars('ob',10,'r:h C#5:h:ss | D5:w | E5:w:ts | E5:h:te:se A5:h:ts | A5:w:te | A5:q:ss G5:h F#5:q:ts')
bars('cl',10,'r:h D#4:h:ss | E4:w | F#4:w:ts | F#4:h:te:se B4:h:ss:ts | B4:h:te D#5:h | E5:w')
for pid in ['ob','cl']:
    words(pid,10,'1.',8)
    dynamics(pid,10,'p',8)
    wedge(pid,10,'crescendo',9)
    wedge(pid,11,'stop',16)
    dynamics(pid,12,'mf')
put('fl',14,join(seq('r:q'),sext('D5:s:ss E5:s F#5:s G5:s A5:s B5:s'),seq('C#6:h')))
put('fl',15,'D6:w')
dynamics('fl',14,'mf',4)
for pid in ('hn12','hn34'):
    put(pid,15,'r:q D4:q:ss C#5:q D5:q')
    dynamics(pid,15,'mf',4)
words('hn34',15,'3.',4)
def piano_wave(m, pitches, rhythm=None):
    ns=pitches.split()
    put('pf',m,' '.join(n+':'+d for n,d in zip(ns,rhythm or ['e']*8)))
    for i in range(len(ns)-1):
        if ns[i]==ns[i+1]:
            data['pf'][m][1][i]['tie_start']=True
            data['pf'][m][1][i+1]['tie_stop']=True
for m in range(13,17):
    piano_wave(m,'C#6 D6 F#6 A6 A6 F#6 D6 C#6')
    if m!=13:data['pf'][m][1][0]['tie_stop']=True
    data['pf'][m][1][-1]['tie_start']=True
dynamics('pf',13,'mp')
words('pf',13,'con pedale')
bars('v1',10,'r:h C#4:h | D4:w | E4:w:ts | E4:h:te A4:h:ts | A4:h:te C#5:h | D5:w')
bars('v2',9,'B3:w:ts | B3:w:te:ts | B3:w:te:ts | B3:w:te | D4:w:ts | D4:h:te E4:h | G4:w:ts')
bars('va',10,'A3:w:ts | A3:h:te G3:h:ts | G3:w:te | C#4:w | B3:h D4:h | F#4:w:ts')
bars('vc',13,'F#3:w:ts | F#3:w:te | E3+B3:w:ts')
words('vc',15,'div.')
put('cb',15,'E3:w:ts')
for pid,m,off in [('v1',10,8),('v2',9,0),('va',10,0)]:
    dynamics(pid,m,'p',off)
    wedge(pid,m,'crescendo',off+1)
    wedge(pid,12,'stop',16)
for pid,m in [('v1',13),('v2',13),('va',13),('vc',13),('cb',15)]:dynamics(pid,m,'mf')

# PDF 152, mm16–21. Sustained upper/lower horn voices separate at m19.
bars('fl',16,'C#6:w:se | C#6:h:ss B5:h:ts | B5:h:te A5:h:ts | A5:h:te:se G5:h:ts | G5:w:te:ts | G5:h:te r:h')
bars('ob',16,'F#5:h:te E5:h:ts | E5:h:te F#5:h:se')
put('ob',18,join(seq('r:q F#4:q:ss'),tri('E5:q D5:q C#5:q:se')))
bars('ob',19,'D5:w:ts | D5:w:te:ts | D5:h:te r:h')
bars('cl',16,'D#5:w:se | D#5:h:ss C#5:h:ts | C#5:h:te B4:h:ts | B4:h:te:se A4:h:ts | A4:w:te:ts | A4:h:te r:h')
put('bs',19,'C2:e:ss G2:e D3:e E3:e:ts E3:e:te G3:e D4:e E4:e:ts')
bars('bs',20,'E4:w:te:ts | E4:h:te:se r:h')
words('bs',19,'1.')
dynamics('bs',19,'mf')
for p in ('hn12','hn34'):
    bars(p,16,'C#5:h B4:h:ts | B4:h:te:se G#4:h:ss:ts')
    put(p,18,join(tri('G#4:q:te A4:q C#5:q'),seq('E5:h:ts')))
    low='B4' if p=='hn12' else 'G4'
    put(p,19,'E5:h:te:se D5:h:ts')
    putv(p,19,2,low+':w:ts')
    if p=='hn34':dynamics(p,19,'mf')
    put(p,20,'D5:w:te:ts')
    putv(p,20,2,low+':w:te:ts')
    put(p,21,'D5:h:te r:h')
    putv(p,21,2,low+':h:te r:h')
put('cy',21,'r:q u:h.:tr:ts')
dynamics('cy',21,'p',4)
words('cy',21,'Suspended Cymbal   w/stick',4)
wedge('cy',21,'crescendo',5)
wedge('cy',21,'stop',16)
dynamics('cy',21,'mf',16)
def forward(units):
    return {'forward':True,'dur':Fraction(units)}
def harp_run(pitches):
    return seq(' '.join(n+':t' for n in pitches.split()))
put('hp',17,seq('r:h')+harp_run('D4 E4 F#4 G4 A4 B4 C#5')+[forward(Fraction(9,2))],2)
data['hp'][17][2][-2]['gliss_start']=True
dynamics('hp',17,'mp',8,2)
put('hp',18,harp_run('C#6 B5 A5 G5 F#5 E5 D5')+[forward(Fraction(9,2))]+seq('r:h'))
data['hp'][18][1][0]['gliss_stop']=True
words('hp',18,'gliss. ↓',4)
for m in (17,18):
    piano_wave(m,'C#6 D6 F#6 A6 A6 F#6 D6 C#6')
    data['pf'][m][1][0]['tie_stop']=True
    if m==17:data['pf'][m][1][-1]['tie_start']=True
for m in (19,20):
    piano_wave(m,'C6 D6 G6 A6 A6 G6 D6 C6')
    if m==20:data['pf'][m][1][0]['tie_stop']=True
    data['pf'][m][1][-1]['tie_start']=True
put('pf',21,'C6:w:te')
bars('v1',16,'C#5:w | C#5:h B4:h:ts | B4:h:te A4:h:ts | A4:h:te G4:h:ts | G4:w:te:ts | G4:h:te r:h')
bars('v2',16,'G4:w:te | E4:h F#4:h:ts | F#4:w:te | E4:w:ts | E4:w:te:ts | E4:h:te r:h')
bars('va',16,'F#4:h:te E4:h | B3:h C#4:h:ts | C#4:w:te | D4:w:ts | D4:w:te:ts | D4:h:te r:q F#3:q')
bars('vc',16,'E3+B3:w:te | D3+A3:w:ts | D3+A3:w:te | C3+G3:w:ts | C3+G3:w:te:ts | C3+G3:h:te r:q F#3:q')
bars('cb',16,'E3:w:te | D3:w:ts | D3:w:te | C3:w:ts | C3:w:te:ts | C3:h:te r:h')
for p in ('va','vc'):dynamics(p,21,'mp',12)
words('vc',21,'unis.',12)
words('fl',20,'rit.')
for p in ('fl','ob','cl','bs','hn12','hn34','v1','v2','va','vc','cb'):
    wedge(p,20,'diminuendo')
    wedge(p,21,'stop',8)

# PDF 153, C and D, mm22–32. Vocal events come from the singer's revision.
# The C cymbal rings from m21; the staveless opening system omits the release.
for p,n in [('fl','F#6'),('ob','F#5')]:
    put(p,25,n+':w')
    data[p][25][1][0]['trill']=True
    dynamics(p,25,'mf')
    wedge(p,25,'diminuendo',1)
    wedge(p,25,'stop',16)
    dynamics(p,25,'p',16)
put('hp',22,seq('r:q')+harp_run('A6 G6 F#6 E6 D6 C#6 B5')+[forward(Fraction(17,2))])
words('hp',22,'gliss. ↓',8)
dynamics('hp',22,'mp',4)
bars('pf',22,'A4+D5+F#5:w | A3+D4+F#4:w')
bars('pf',22,'D4+F#4:w | E3+G3:w | B2+F#3:w | A3+C#4+D4+E4:w | G3+D4:w | A2+D3:w',2)
put('pf',24,'G3+A3+C#4+E4:h. r:s G4:s:ss A4:s D5:s')
put('pf',25,join(seq('E5:e A5:s D6:s'),tri('C#6:e D6:e E6:e'),tri('A6:e D7:e F#7:e'),seq('A7:q:se')))
direction('pf',25,'octave-shift','down',8)
direction('pf',25,'octave-shift','stop',16)
bars('pf',26,'E4+A4+C#5:w | E3+A3+C#4:h:ss E4+A4+C#5:h:se')
dynamics('pf',22,'mp')
bars('v1',22,'G5:w:ts | G5:w:te | F#5:w:ts | F#5:w:te | E5:w:ts | E5:w:te')
bars('v2',22,'B4:q:ss C#5:h:se D5:q:ts | D5:h:te C#5:h | D5:w:ts | D5:w:te | A4:w:ts | A4:w:te')
bars('va',22,'E4:w:ts | E4:w:te:ts | E4:h:te B4:h:ts | B4:h:te A4:h | F#4:h E4:h:ts | E4:h:te D4:h')
bars('vc',22,'B3:w:ts | B3:h.:te F#3:q | C#4:h D4:h:ts | D4:h.:te F#3:q | C#4:w:ts | C#4:h.:te F#3:q')
bars('cb',26,'A2:w:ts | A2:w:te')
for p in ['v1','v2']:dynamics(p,22,'mp')
dynamics('cb',26,'mp')
put('ob',29,join(seq('r:h'),tri('A#4:q B4:q C#5:q')))
put('ob',30,join(seq('D5:q B4:e B4:e'),tri('B4:q B4:q C#5:q')))
put('ob',31,join(tri('D5:e D5:e E5:e'),seq('F#5:q:ts'),tri('F#5:q:te r:q r:q')))
dynamics('ob',29,'mf',8)
wedge('ob',31,'diminuendo',4)
wedge('ob',31,'stop',10)
dynamics('ob',31,'p',10)
put('cl',31,join(seq('r:q G#5:q:ss:ts'),tri('G#5:q:te F#5:q E5:q')))
put('cl',32,join(seq('D#5:q C#5:e C#5:e'),tri('C#5:q E5:q D#5:q')))
dynamics('cl',31,'p',4)
wedge('cl',31,'crescendo',4)
wedge('cl',31,'stop',8)
dynamics('cl',31,'mf',8)
for p,a,b in [('bs','E3','B2'),('hn34','D4+A4','E4+G#4'),('tu','E2','B1')]:
    bars(p,30,f'{a}:w:ts | {a}:w:te | {b}:w:ts')
    dynamics(p,30,'mp' if p=='hn34' else 'mf')
bars('hn12',30,'E4+C#5:w | E4+D5:w | F#4+B4:w:ts')
data['hn12'][30][1][0]['tie_start_pitches']={'E4'}
data['hn12'][31][1][0]['tie_stop_pitches']={'E4'}
dynamics('hn12',30,'mp')
put('ti',29,'F#2:w:tr')
ti_grace=seq('E3:s:gr E3:s:gr E3:q r:q r:h')
put('ti',30,ti_grace)
dynamics('ti',29,'mp')
wedge('ti',29,'crescendo',1)
wedge('ti',29,'stop',16)
dynamics('ti',30,'f')
put('bd',30,'u:q r:q r:h')
words('bd',30,'Bass Drum')
dynamics('bd',30,'f')
bars('cy',29,'u:w:tr:ts | u:q:te r:q r:h')
dynamics('cy',29,'p')
wedge('cy',29,'crescendo',1)
wedge('cy',29,'stop',16)
dynamics('cy',30,'f')
for m in (30,32):
    put('bells',m,'r:h B4:h:ls')
dynamics('bells',30,'f',8)
put('hp',29,seq('r:h')+harp_run('C#7 B6 A#6 G6 F#6 E6 D6')+[forward(Fraction(9,2))])
dynamics('hp',29,'f',8)
words('hp',29,'gliss. ↓',12)
put('pf',28,'F#3+A#3:h F#3+A#3:h')
put('pf',28,'F#2+C#3:w',2)
# Shared arpeggio crosses from lower to upper staff. The low pedal is a
# separate voice in m29 and rings underneath the figure.
put('pf',29,[forward(12)]+seq('A#4:s C#5:s E5:s F#5:s:se'))
put('pf',29,join(seq('F#1:e:ss F#2:e'),tri('C#3:e E3:e F#3:e'),seq('A#3:s C#4:s E4:s F#4:s'),[forward(4)]),2)
putv('pf',29,6,'F#1:w',2)
bars('pf',30,'r:q F#3+G3+D4:q F#4+G4+D5:h | F#5+G5+B5+D6:h D4+F#4+G4+B4+D5:h | E3+G3+B3+C#4+D4:h E4+A4+C#5+D5:h')
bars('pf',30,'E1+E2:w:ts | E1+E2:w:te | B1+B2:w:ts',2)
dynamics('pf',30,'mf')
bars('v1',28,'F#5:w | F#5:h A#5:h | B5:w:ts | B5:h:te E5:h | F#5:w:ts')
bars('v2',28,'C#5:w:ts | C#5:w:te | D5:w:ts | D5:h:te C#5:h | D5:w')
bars('va',28,'F#4:w | E4:w | A4:h G4:h:ts | G4:h:te F#4:h | C#5:h B4:h')
bars('vc',28,'A#3:w:ts | A#3:h:te F#3:h | D4:w:ts | D4:h:te C#4:h | B3:w')
bars('cb',28,'F#2:w:ts | F#2:w:te | E3:w:ts | E3:w:te | B2:w:ts')
for p in ('v1','v2','va','vc','cb'):
    wedge(p,29,'crescendo')
    wedge(p,29,'stop',16)
    dynamics(p,30,'mf')

# Vocal revision spans every sung passage. Remaining measures have either a
# printed rest on the vocal staff or an omitted tacet staff in a short system.
revision, vocal_report = load_revision()
for pid, measures in revision.items():
    for m, events in measures.items():put(pid,m,events)

def export():
    global PARTS, GROUP_START, GROUP_END, CHECKPOINT, FINAL_BAR, DESCRIPTION, SYSTEMS
    score_dir=ROOT/'中间产物/录入中'
    score_dir.mkdir(parents=True,exist_ok=True)
    CHECKPOINT=32
    FINAL_BAR=None
    DESCRIPTION=f'Orchestral transcription in progress, measures 1–{CHECKPOINT} of {N}.'
    save_score(score_dir/'06_super-star-spectacle_总谱录入中.musicxml')
    PARTS=[p for p in ORCHESTRA if p[0] in revision]
    GROUP_START={0:('Vocals',1)}
    GROUP_END={1:1}
    CHECKPOINT=N
    FINAL_BAR=N
    SYSTEMS={1}
    for m, label in [(20,'rit.'),(50,'Break'),(94,'Break'),(107,'rit.'),(108,'Fill')]:
        words('vo1',m,label)
    DESCRIPTION='Vocal parts, measures 1–272. Sung notes and lyrics follow the user-edited LilyPond score.'
    out=ROOT/'中间产物/MusicXML'
    out.mkdir(parents=True,exist_ok=True)
    save_score(out/'06_super-star-spectacle_双人声.musicxml')
if __name__=='__main__':export()
