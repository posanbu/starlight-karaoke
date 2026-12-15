# Original pages 154-155: all five woodwinds checked, mm33-42.
put('fl',33,join(seq('r:q F#5:e:ss F#5:e'),tri('F#5:q A5:q G5:q')))
put('fl',34,'F#5:s:gr E5:w:se')
dynamics('fl',33,'mf',4)
put('cl',33,'D#5:e C#5:q.:ts C#5:h:te:se')
put('cl',34,join(seq('r:q F#4:e:ss F#4:e'),tri('F#4:q A4:q G#4:q')))
put('cl',35,'E4:s:gr D#4:w:se')
wedge('cl',35,'diminuendo')
wedge('cl',35,'stop',16)
bars('bs',33,'B2:w:te | A2:w | F#2:w | F#2:w | r:h B3:h:ss | A3:h G3:h | E3:w:se | B1+B2:w:ts:acc | B1+B2:h:te')
wedge('bs',35,'diminuendo')
wedge('bs',35,'stop',16)
wedge('bs',36,'crescendo')
wedge('bs',36,'stop',15)
dynamics('bs',36,'f',15)
dynamics('bs',37,'mf',8)
words('bs',37,'cantabile',8)
wedge('bs',39,'crescendo')
wedge('bs',39,'stop',16)
dynamics('bs',40,'sfp')
wedge('bs',40,'crescendo',1)
wedge('bs',41,'stop',8)
dynamics('bs',41,'f',8)
for pid in ('pic','fl','ob','cl'):
    pitches=('C#5 D#5 E5 F#5 G#5 A5 B5 C#6' if pid=='cl' else 'B4 C#5 D5 E5 F#5 G5 A5 B5').split()
    put(pid,40,join(seq('r:q'),sept(' '.join(x+':s'+(':ss' if i==0 else ':se' if i==6 else '') for i,x in enumerate(pitches[:7]))),seq(pitches[-1]+':h:ts')))
    put(pid,41,pitches[-1]+':h:te')
    dynamics(pid,40,'f',4)
    words(pid,40,'tr',8)
    if pid in ('ob','cl'):words(pid,40,'a2',4)
# Page 156, mm43-52: winds tacet mm43–49.
bars('ob',50,'r:h r:q r:e B4:s:ss C5:s:se | C#5:h:ten D5:h:ten | E#5:h:ten F#5:q:ten E#5:s:ss E5:s D#5:s D5:s:se')
bars('cl',50,'r:h r:q r:e F#4:s:ss F##4:s:se | G#4:h:ten A4:h:ten | D5:h:ten D#5:q:ten B#4:s:ss B4:s A#4:s A4:s:se')
for pid in ('ob','cl'):
    dynamics(pid,50,'f',14)
_ww_pattern = 'E2:s:ss F#2:e:se E2:s:ss F#2:e:se E2:s:ss F#2:s:ts F#2:s:te:se E2:s:ss F#2:e:se'
put('bs',51,_ww_pattern+' r:q')
put('bs',52,_ww_pattern+' G2:q')
dynamics('bs',51,'f')
words('bs',51,'a2')
# Page 157: mm53–56. Piccolo tacet.
put('fl',54,join(seq('r:h r:q'),sept('C#5:s:ss D5:s E5:s F#5:s G5:s A5:s B5:s:se')))
dynamics('fl',54,'f',12)
bars('fl',55,'C#6:h:ten D6:h:ten | E#6:h:ten F#6:q:ten E#6:s:ss E6:s D#6:s D6:s:se')
bars('ob',53,'C#5:h:ten D5:h:ten | E#5:h:ten F#5:q:ten r:q | F#5:h:ten G5:h:ten | C6:h:ten C#6:q:ten A#5:s:ss A5:s G#5:s G5:s:se')
put('cl',53,'G#4:h:ten A4:h:ten')
put('cl',54,join(seq('D5:h:ten D#5:q:ten'),sept('D#4:s:ss E4:s F#4:s G#4:s A4:s B4:s C#5:s:se')))
bars('cl',55,'D#5:h:ten E5:h:ten | F##5:h:ten G#5:q:ten F##5:s:ss F#5:s E#5:s E5:s:se')
put('bs',53,_ww_pattern+' r:q')
put('bs',54,'E2:s:ss F#2:e:se E2:s:ss F#2:e:se E2:s:ss F#2:s:ts F#2:s:te:se G2:e F#2:s:ts F#2:e:te E#2:e')
put('bs',55,_ww_pattern+' r:q')
put('bs',56,_ww_pattern+' G2:q')
# Page 158: mm57–62.
bars('fl',57,'C#6:h:ten D6:h:ten | E#6:h:ten F#6:h')
bars('ob',57,'F#5:h:ten G5:h:ten | C6:h:ten C#6:h')
bars('cl',57,'D#5:h:ten E5:h:ten | F##5:h:ten G#5:h')
for pid in ('fl','ob','cl'):
    words(pid,58,'tr',8)
for pid in ('pic','fl','ob'):
    put(pid,60,join(seq('r:h r:q'),sept('C#5:s:ss D#5:s E5:s F#5:s G#5:s A5:s B5:s:se')))
    bars(pid,61,'C#6:h:acc C6:h:acc | B5:h:acc Bb5:h:acc')
put('cl',60,join(seq('r:h r:q'),sept('D#5:s:ss E#5:s F#5:s G#5:s A#5:s B5:s C#6:s:se')))
bars('cl',61,'D#6:h:acc D6:h:acc | C#6:h:acc C6:h:acc')
put('bs',57,_ww_pattern+' r:q')
put('bs',58,'E2:s:ss F#2:e:se E2:s:ss F#2:e:se E2:s:ss F#2:s:ts F#2:s:te:se G2:e A2:s:ts A2:e:te A2:e')
bars('bs',59,'F2:h:acc F#2:h:acc | G2:h:acc A2:h:acc | F2:h:acc F#2:h:acc | G2:h:acc A2:h:acc')
dynamics('bs',59,'f')
# Pages 159–160: mm63–74 all winds tacet. Page 160 pickup mm75–76.
for pid, lower, upper, mid, end in [
    ('fl','D5','D6','C#6','B5'),('ob','D4','D5','C#5','A4'),('cl','E4','E5','D#5','B4'),
]:
    put(pid,75,join(seq(f'r:q r:e {lower}:e:ss'),tri(f'{upper}:q:ten:se {upper}:q:ten {upper}:q:ten')))
    put(pid,76,f'{upper}:q:ss {mid}:h {end}:q:se')
    dynamics(pid,75,'f',6)
    if pid in ('ob','cl'):words(pid,75,'a2',6)
bars('bs',75,'D3:w:acc | C#3:w:acc')
dynamics('bs',75,'f')
# Page 161 mm77–81.
bars('pic',79,'C6:h:acc Bb5:h:acc | B5:h:acc C6:h:acc | A5:w')
bars('fl',77,'C6:h:ss B5:h | F#5:h G#5:h:se | C6:h:acc Bb5:h:acc | B5:h:acc C6:h:acc | A6:w')
bars('ob',77,'C5:h:ss B4:h | F#4:h G#4:h:se | F#5+C6:h:acc Bb5:h:acc | G5+B5:h:acc Ab5+C6:h:acc | A5:w')
bars('cl',77,'D5:h:ss C5:h | G#4:h A#4:h:se | G#4+D5:h:acc C5:h:acc | A4+C#5:h:acc Bb4+D5:h:acc | B4:w')
bars('bs',77,'C3:w:acc | Bb2:w:acc | A2:h.:acc G2:q:ts:acc | G2:h:te F2:h:ts:acc | F2:w:te')
for pid in ('pic','fl','ob','cl'):
    dynamics(pid,79,'f');words(pid,79,'marc.')
    dynamics(pid,81,'sfp');words(pid,81,'tr')
    wedge(pid,81,'crescendo',1);wedge(pid,81,'stop',15);dynamics(pid,81,'ff',15)
# Page 162: mm82–85 woodwind tacet.
for pid in ('pic','fl','ob','cl'):
    if pid in ('pic','fl'):
        _ww_riff = 'F#6:q:ss:ts F#6:s:te E#6:s E6:s D#6:s E#6:s E6:s D#6:s D6:s:se r:q'
    elif pid == 'ob':
        _ww_riff = 'F#5:q:ss:ts F#5:s:te E#5:s E5:s D#5:s E#5:s E5:s D#5:s D5:s:se r:q'
    else:
        _ww_riff = 'G#5:q:ss:ts G#5:s:te F##5:s F#5:s E#5:s F##5:s F#5:s E#5:s E5:s:se r:q'
    put(pid,86,_ww_riff)
    dynamics(pid,86,'f')
    if pid in ('ob','cl'):words(pid,86,'a2')
put('bs',86,_ww_pattern+' r:q')
dynamics('bs',86,'f')
# Page 163 mm87–90.
for pid, p87, p89 in [
    ('pic','G6 F#6 E#6 E6 F#6 E#6 E6 D#6','G#5 A5 B5 C#6 A5 B5 C#6 D6 B5 C#6 D6 E6 C#6 D6 E6 E#6'),
    ('fl','G6 F#6 E#6 E6 F#6 E#6 E6 D#6','G#5 A5 B5 C#6 A5 B5 C#6 D6 B5 C#6 D6 E6 C#6 D6 E6 E#6'),
    ('ob','G5 F#5 E#5 E5 F#5 E#5 E5 D#5','G#4 A4 B4 C#5 A4 B4 C#5 D5 B4 C#5 D5 E5 C#5 D5 E5 E#5'),
    ('cl','A5 G#5 F##5 F#5 G#5 F##5 F#5 E#5','A#4 B4 C#5 D#5 B4 C#5 D#5 E5 C#5 D#5 E5 F#5 D#5 E5 F#5 F##5'),
]:
    pp=p87.split()
    put(pid,87,pp[0]+':q:ss:ts '+' '.join(p+':s'+(':te' if i==0 else ':se' if i==7 else '') for i,p in enumerate(pp))+' r:q')
    put(pid,88,data[pid][86][1][:10])
    put(pid,89,' '.join(p+':s'+(':ss' if i%4==0 else ':se' if i%4==3 else '') for i,p in enumerate(p89.split())))
    put(pid,90,data[pid][86][1][:10])
put('bs',87,_ww_pattern+' G2:q')
put('bs',88,_ww_pattern+' r:q')
put('bs',89,data['bs'][54][1])
put('bs',90,_ww_pattern+' r:q')
# Pages 164–165 mm91–100. Woodwinds tacet mm94–95.
for pid in ('pic','fl','ob','cl'):
    for _dest,_src in [(91,87),(92,88),(93,89)]:
        put(pid,_dest,data[pid][_src][1])
put('bs',91,data['bs'][87][1])
put('bs',92,data['bs'][88][1])
put('bs',93,data['bs'][58][1])
for pid,p in [('pic','G5'),('fl','G6'),('ob','G5'),('cl','A5')]:
    bars(pid,96,f'{p}:w:ts | {p}:w:te | {p}:w:ts | {p}:w:te | {p}:w:ts')
    dynamics(pid,96,'f')
    for _measure in (96,98,100):words(pid,_measure,'tr')
bars('bs',96,'G2+D3:w:ts:acc | G2+D3:w:te | G2+F3:w:acc | G2+E3:h:acc G2+C3:h:acc | G2+D3:w:ts:acc')
dynamics('bs',96,'f')
# Page 166 mm101–104.
for pid,p,ascending,descending,final in [
    ('pic','G5','Bb4 C5 D5 Eb5 F5 G5 A5','Bb5 A5 G5 F5 Eb5 D5 C5','Bb4'),
    ('fl','G6','Bb5 C6 D6 Eb6 F6 G6 A6','Bb6 A6 G6 F6 Eb6 D6 C6','Bb5'),
    ('ob','G5','Bb4 C5 D5 Eb5 F5 G5 A5','Bb5 A5 G5 F5 Eb5 D5 C5','Bb4'),
    ('cl','A5','C5 D5 E5 F5 G5 A5 B5','C6 B5 A5 G5 F5 E5 D5','C5'),
]:
    bars(pid,101,f'{p}:w:te | {p}:w:ts | {p}:w:te')
    words(pid,102,'tr')
    put(pid,104,join(seq('r:q'),sept(' '.join(n+':s'+(':ss' if i==0 else '') for i,n in enumerate(ascending.split()))),sept(' '.join(n+':s' for n in descending.split())),seq(f'{final}:e:se r:e')))
bars('bs',101,'G2+D3:w:te | G2+F#3:w:acc | G2+F#3:h:acc G2+C3:h:acc | r:h G2+Eb3:h:acc')
# Page 167 mm105–108.
for pid,asc,desc,last,fill in [
 ('pic','C5 D5 D#5 F5 G5 A5 Bb5','C6 Bb5 A5 G5 F5 D#5 D5','C5','F5 G5 Bb5 C6 D6 F6'),
 ('fl','C6 D6 D#6 F6 G6 A6 Bb6','C7 Bb6 A6 G6 F6 D#6 D6','C6','F5 G5 Bb5 C6 D6 F6'),
 ('ob','C5 D5 D#5 F5 G5 A5 Bb5','C6 Bb5 A5 G5 F5 D#5 D5','C5','F4 G4 Bb4 C5 D5 F5'),
 ('cl','D5 E5 E#5 G5 A5 B5 C6','D6 C6 B5 A5 G5 E#5 E5','D5','G4 A4 C5 D5 E5 G5'),
]:
    put(pid,106,join(seq('r:q'),sept(' '.join(n+':s'+(':ss' if i==0 else '') for i,n in enumerate(asc.split()))),sept(' '.join(n+':s' for n in desc.split())),seq(f'{last}:e:se r:e')))
    put(pid,108,'r:h r:e '+' '.join(n+':s'+(':ss' if i==0 else ':se' if i==5 else '') for i,n in enumerate(fill.split())))
bars('bs',105,'G2+Eb3:h:acc G2+Eb3:h:acc | G2+F3:w:acc | G2+F3:w:acc')
dynamics('bs',107,'sfp')
wedge('bs',107,'crescendo',1);wedge('bs',107,'stop',15);dynamics('bs',107,'f',15)
# Page 168 mm109–112.
for pid,hit,held,run in [
 ('pic','G6','Eb6','G5 A5 Bb5 C6 D6 Eb6 F6'),
 ('fl','G6','Eb6','G5 A5 Bb5 C6 D6 Eb6 F6'),
 ('ob','G5','Eb5','G4 A4 Bb4 C5 D5 Eb5 F5'),
 ('cl','A5','F5','A4 B4 C5 D5 E5 F5 G5'),
]:
    put(pid,109,f'{hit}:e:acc r:e r:q r:h')
    put(pid,112,join(seq(f'{held}:h.'),sept(' '.join(n+':s'+(':ss' if i==0 else ':se' if i==6 else '') for i,n in enumerate(run.split())))))
    dynamics(pid,112,'f');words(pid,112,'tr')
bars('bs',109,'G2:e:st r:e G2:e:st r:e r:e G2:e:st r:e Bb2:e:st | r:q Bb2:e:st r:e r:e Bb2:e:st r:q | C3:e:st r:e C3:e:st r:e r:e C3:e:st D3:e:st Eb3:e:st | r:q Eb3:e:st r:e F2:e:st r:e F2:e:st r:e')
dynamics('bs',109,'f');words('bs',109,'a2')
# Pages 169–171 mm113–126.
for pid in ('pic','fl','ob','cl'):
    put(pid,113,data[pid][109][1])
    if pid!='fl':
        _scale=[e for e in data[pid][112][1] if e.get('tuplet')]
        put(pid,116,join(seq('r:h r:q'),_scale))
        dynamics(pid,116,'f')
        put(pid,117,data[pid][109][1])
for _dest,_src in [(113,109),(114,110),(115,111),(116,112),(117,109),(118,110),(119,111),(120,112),(121,109),(122,110)]:
    put('bs',_dest,[e for e in data['bs'][_src][1] if 'pitch' in e])
bars('bs',123,'C3:e:st r:e C2:h.:ts | C2:w:te')
bars('fl',117,'r:e G4:e:acc Bb4:e:acc C5:e:acc Db5:s:acc:ss C5:s Bb4:e:se r:q | r:e Db5:s:ss D5:s:se F5:s:ss G5:s:se F5:s:ss D5:s:se Db5:s:ss C5:s:se Bb4:s:ss G4:s:se F4:e r:e | r:e F5:q.:tr G5:e F5:s:ss G5:s:se r:e Bb5:e:acc | Bb5:e:acc Bb5:e:acc Bb5:e:acc Bb5:e:acc G5:s:ss F5:s Db5:s C5:s Bb4:s G4:s:se r:e | r:q r:s D5:s:ss F5:s D5:s:se F5:s:ss G5:s:se r:e r:q | r:q r:e Bb5:e Bb5:e. G5:s r:q')
dynamics('fl',117,'fff',2)
words('fl',117,'ad lib. solo',2);words('fl',119,'Flutterzunge',2)
bars('fl',125,'r:h Bb5:h:tr:ts | Bb5:h:tr:te G5:s:ss F5:s D5:e:se F5:s:ss G5:e:se r:s')
# Page 172 mm127–132.
bars('fl',127,'r:q r:e F4:s:ss F#4:s:se G4:s:ss Bb4:s:se C5:s:ss Db5:s:se D5:s:ss F#5:s:se G5:s:ss D5:s:se | F5:s:ss G5:e:se r:s r:q r:h | r:q G4:q D6:q G4:q | r:q F6:e:acc E6:e:acc D6:e:acc C6:s:acc:ss Bb5:s:se r:s G5:s:acc:ss F5:e:se')
data['fl'][129][1][1].update(gliss_start=True)
data['fl'][129][1][2].update(gliss_stop=True,gliss_start=True)
data['fl'][129][1][3].update(gliss_stop=True)
put('bs',132,'r:h r:q F3:s:ss D3:s C3:s Bb2:s:se')
words('bs',132,'a2',12);dynamics('bs',132,'f',12)
# Page 173 mm133–136.
for pid,first,second,fourth in [
 ('fl','G6:e:st G6:e:st F6:e:st F6:e:st E6:e:st Eb6:s:st r:e D6:e:st','G5:e:st Bb5:e:st G5:e:st Db6:e:st C6:s:ss Bb5:s:se r:s G5:s:ss F5:e:se','G6:e:st F6:s:ss Eb6:s:se D6:e:st C6:e:st A5:s:ss C6:s:se r:s D6:e.:st'),
 ('ob','G5:e:st G5:e:st F5:e:st F5:e:st E5:e:st Eb5:s:st r:e D5:e:st','G4:e:st Bb4:e:st G4:e:st Db5:e:st C5:s:ss Bb4:s:se r:s G4:s:ss F4:e:se','G5:e:st F5:s:ss Eb5:s:se D5:e:st C5:e:st A4:s:ss C5:s:se r:s D5:e.:st'),
 ('cl','A5:e:st A5:e:st G5:e:st G5:e:st F#5:e:st F5:s:st r:e E5:e:st','A4:e:st C5:e:st A4:e:st E5:e:st D5:s:ss C5:s:se r:s A4:s:ss G4:e:se','E5:e:st C5:s:ss A4:s:se G4:e:st G4:e:st E4:s:ss G4:s:se r:s A4:e.:st'),
]:
    put(pid,133,first.replace(':e:st E',':e:st E',1).replace('E6:e:st','E6:e.:st').replace('E5:e:st Eb5','E5:e.:st Eb5').replace('F#5:e:st F5','F#5:e.:st F5'))
    put(pid,134,'r:e '+second)
    put(pid,136,'r:e '+fourth)
    dynamics(pid,133,'f')
    if pid in ('ob','cl'):words(pid,133,'a2')
bars('bs',133,'G2:e:st r:e B2:e:st r:e C3:e.:st Db3:s:st r:e D3:e:st | r:e G2:e:st F2:e:st r:e F2:e.:st G2:s:st r:e G#2:e:st | G2:e:st r:e B2:e:st r:e C3:e.:st Db3:s:st r:e D3:e:st | r:e G2:e:st F2:e:st r:e G2:e.:st F2:s:st r:e E2:e:st')
# Pages 174–176 mm137–150.
for pid,p in [('fl','G6'),('ob','G5')]:
    put(pid,138,p+':w')
    data[pid][138][1][0]['trill']=True
    dynamics(pid,138,'f')
for _dest,_src in [(143,117),(144,118),(145,119),(146,120),(147,121),(148,122)]:
    put('fl',_dest,data['fl'][_src][1])
put('fl',149,'r:q r:e. Db6:s:ss D6:e:se Db6:s:ss C6:s:se Bb5:s:ss G5:s:se r:e')
# Page 177 mm151–155; wind trill holds continue into next page.
for pid,p in [('pic','G5'),('fl','G6'),('ob','G5'),('cl','A5')]:
    bars(pid,151,f'{p}:w:ts | {p}:w:te | {p}:w:ts | {p}:w:te | {p}:w:ts')
    for _measure in (151,153,155):data[pid][_measure][1][0]['trill']=True
    dynamics(pid,151,'f')
bars('bs',151,'G2:h:ss D3:h | A3:h G3:h:se | G2:h:ss D3:h | C4:h G3:h:se | G2:h:ss D3:h')
dynamics('bs',151,'f')
# Pages 178–179 mm156–163.
for pid,p,lo,hi in [
 ('pic','G5','Bb4 C5 D5 Eb5 F5 G5 A5 Bb5','C5 D5 Eb5 F5 G5 A5 Bb5 C6'),
 ('fl','G6','Bb5 C6 D6 Eb6 F6 G6 A6 Bb6','C6 D6 Eb6 F6 G6 A6 Bb6 C7'),
 ('ob','G5','Bb4 C5 D5 Eb5 F5 G5 A5 Bb5','C5 D5 Eb5 F5 G5 A5 Bb5 C6'),
 ('cl','A5','C5 D5 E5 F5 G5 A5 B5 C6','D5 E5 F5 G5 A5 B5 C6 D6'),
]:
    bars(pid,156,f'{p}:w:te | {p}:w:ts | {p}:w:te')
    data[pid][157][1][0]['trill']=True
    for _measure,_scale in [(159,lo),(161,hi)]:
        pp=_scale.split()
        put(pid,_measure,join(seq('r:q'),sept(' '.join(n+':s'+(':ss' if i==0 else '') for i,n in enumerate(pp[:-1]))),sept(' '.join(n+':s' for n in pp[:0:-1])),seq(f'{pp[0]}:e:se r:e')))
bars('bs',156,'A3:h G3:h:se | G2:h:ss D3:h | C4:h G3:h:se')
# Pages 179–184 mm163–189: explicit alternation of numbered players.
_ww_modules = {
 'pic':('E5 G5 B5 C6 B5 G5 E5 G5','B5 C6 B5 G5 E5 G5 B5 C6'),
 'fl': ('E5 G5 B5 C6 B5 G5 E5 G5','B5 C6 B5 G5 E5 G5 B5 C6'),
 'ob': ('E4 G4 B4 C5 B4 G4 E4 G4','B4 C5 B4 G4 E4 G4 B4 C5'),
 'cl': ('G4 B4 D5 E5 D5 B4 G4 B4','D5 E5 D5 B4 G4 B4 D5 E5'),
 'bs': ('E3 G3 B3 C4 B3 G3 E3 G3','B3 C4 B3 G3 E3 G3 B3 C4'),
}
_ww_stacc = lambda s:' '.join(n+':e:st' for n in s.split())
for pid,ranges in {
 'pic':[(183,186)],
 'fl':[(167,170),(175,178),(183,186)],
 'ob':[(165,189)],
 'cl':[(163,189)],
 'bs':[(163,166),(171,189)],
}.items():
    for aa,bb in ranges:
        for _measure in range(aa,bb+1):
            put(pid,_measure,_ww_stacc(_ww_modules[pid][(_measure-163)%2]))
for pid,markers in {
 'pic':[(183,0)],
 'fl':[(167,0),(175,0),(183,0)],
 'ob':[(165,2),(167,1),(169,2),(171,1),(173,2),(175,1),(177,2),(179,1),(181,2),(183,1),(185,2),(187,1),(189,2)],
 'cl':[(163,1),(165,2),(167,1),(169,2),(171,1),(173,2),(175,1),(177,2),(179,1),(181,2),(183,1),(185,2),(187,1),(189,2)],
 'bs':[(163,1),(165,2),(171,1),(173,2),(175,1),(177,2),(179,1),(181,2),(183,1),(185,2),(187,1),(189,2)],
}.items():
    for mm,player in markers:
        dynamics(pid,mm,'f')
        if player:words(pid,mm,f'{player}.')
# Pages 185–192 mm190–232. Both systems of p186 are wind tacets.
for pid,ranges in {
 'pic':[(191,194)],
 'fl':[(191,194),(212,215),(220,223),(228,231)],
 'ob':[(190,194),(208,231)],
 'cl':[(190,194),(208,231)],
 'bs':[(190,194),(208,231)],
}.items():
    for aa,bb in ranges:
        for mm in range(aa,bb+1):
            phase=(mm-191)%2 if mm<=194 else (mm-208)%2
            put(pid,mm,_ww_stacc(_ww_modules[pid][phase]))
for pid in ('pic','fl','ob','cl','bs'):
    dynamics(pid,191,'f')
    dynamics(pid,193,'mf');wedge(pid,193,'crescendo',1);wedge(pid,194,'stop',15);dynamics(pid,194,'f',15)
for pid in ('ob','cl','bs'):
    for mm,player in [(191,1),(193,2),(194,0)]+[(m,1 if (m-208)%4==0 else 2) for m in range(208,232,2)]:
        words(pid,mm,f'{player}.' if player else 'a2')
        if mm>=208:dynamics(pid,mm,'f')
    # m211 uses a single beam across all four upper and all four lower notes; pitches unchanged.
for mm in (212,220,228):dynamics('fl',mm,'f')
_ww_run='E5 F#5 G5 A5 B5 C6 D6 E6'.split()
put('pic',211,join(seq('r:h'),sept(' '.join(p+':s'+(':ss' if i==0 else '') for i,p in enumerate(_ww_run[:-1]))),sept(' '.join(p+':s' for p in _ww_run[:0:-1]))))
put('pic',212,'E5:e:se r:e r:q r:h')
dynamics('pic',211,'f',8)
bars('pic',222,'D6:w:ts | D6:w:te')
data['pic'][222][1][0]['trill']=True
dynamics('pic',222,'f')
# Pages 192–193 mm232–239.
for pid,pairs in {
 'pic':[('F#5','G5'),('G5','A5'),('A5','B5'),('B5','C6')],
 'fl': [('F#6','G6'),('G6','A6'),('A5','B5'),('B5','C6')],
 'ob': [('F#5','G5'),('G5','A5'),('A5','B5'),('B5','C6')],
 'cl': [('G#4','A4'),('A4','B4'),('B4','C#5'),('C#5','D5')],
}.items():
    for mm in range(232,240):
        a,b=pairs[(mm-232)//2]
        put(pid,mm,' '.join([f'{a}:s:ss {b}:s {a}:e:se:st']*4))
    dynamics(pid,232,'f')
    if pid in ('ob','cl'):words(pid,232,'a2')
bars('bs',232,'D2:q:st D2:q:st D2:q:st D2:q:st | D2:q:st D2:q:st D2:q:st D2:q:st | E2:q:st E2:q:st E2:q:st E2:q:st | E2:q:st E2:q:st E2:e:st F#2:e:st G2:e:st C2:e:st | C2:q:st C2:q:st C2:q:st C2:q:st')
put('bs',237,join(seq('C2:q:st C2:q:st'),tri('C3:e:st E3:e:st D3:e:st'),tri('C3:e:st B2:e:st A2:e:st')))
put('bs',238,'G2:q:st G2:q:st G2:q:st G2:q:st')
put('bs',239,join(seq('G2:q:st G2:q:st G2:q:st'),tri('G2:e:st F#2:e:st E2:e:st')))
dynamics('bs',232,'f');words('bs',232,'a2')
# Pages 193–194 mm240–247.
bars('fl',240,'r:h D6:h:ss | E6:h F#6:h | G6:w:se | D6:h:ss B6:h | B6:w:se | A6:w:ts | A6:w:te | G6:w')
bars('ob',240,'r:h D5+F#5:h:ss | E5+G5:h F#5+A5:h | G5+B5:w:se | D5+G5:h:ss B5+D6:h | B5+D6:w:se | A5+C6:w:ts | A5+C6:w:te | G5+B5:w')
bars('cl',240,'r:h E5+G#5:h:ss | F#5+A5:h G#5+B5:h | A5+C#6:w:se | E5+A5:h:ss C#6+E6:h | C#6+E6:w:se | B5+D6:w:ts | B5+D6:w:te | A5+C#6:w')
bars('bs',240,'D2:w:ts | D2:w:te | E2:w:ts | E2:h:te:ts E2:e:te F#2:e G2:e B1:e | C2:w:ts | C2:w:te | G2:w:ts | G2:h.:te A2:s:ss G2:s F#2:s E2:s:se')
for pid in ('fl','ob','cl','bs'):dynamics(pid,240,'mf',0 if pid=='bs' else 8)
# Pages 195–198 mm248–272.
for pid in ('pic','fl','ob','cl','bs'):
    for _measure in range(248,256):
        put(pid,_measure,[e for e in data[pid][_measure-16][1] if 'pitch' in e])
    dynamics(pid,248,'f')
    if pid in ('ob','cl'):words(pid,248,'a2')
for pid,ranges in {
 'pic':[(256,259)],
 'fl':[(258,259),(262,263)],
 'ob':[(256,263)],
 'cl':[(256,263)],
 'bs':[(260,263)],
}.items():
    for aa,bb in ranges:
        for mm in range(aa,bb+1):
            put(pid,mm,_ww_stacc(_ww_modules[pid][(mm-256)%2]))
bars('bs',256,'D2:w:ts | D2:w:te:ts | D2:w:te:ts | D2:w:te')
for pid in ('ob','cl','bs'):
    for mm in range(256 if pid!='bs' else 260,264,2):
        words(pid,mm,'1.' if (mm-256)%4==0 else '2.')
        dynamics(pid,mm,'f')
dynamics('bs',256,'f')
dynamics('pic',256,'f')
dynamics('fl',258,'f')
# Final mm264–272: all five woodwinds tacet.
