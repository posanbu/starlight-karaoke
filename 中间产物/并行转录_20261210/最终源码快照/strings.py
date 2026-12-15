# PDF 154–155, mm33–42. Explicit rests are verified.
bars('v1',33,'F#5:h:te E5:h | C#5:w | E5:w:ts | E5:w:te | F#5:w:ts | F#5:w:te:ts | F#5:w:te | B5+F#6:w:ts | B5+F#6:h:te | r:w')
putv('v1',37,2,'r:w')
putv('v1',38,2,'E5:w')
putv('v1',39,2,'C#5:w')
bars('v2',33,'B4:w | A4:w | A#4:w:ts | A#4:w:te | r:w | A4:w:ts | A4:w:te | B4+F#5:w:ts | B4+F#5:h:te | r:w')
bars('va',33,'G4:h:ss F#4:h:se | E4:w | F#4:w:ts | F#4:w:te | r:h B3:h | C4:h D4:h | B3+E4:w | F#4:w:ts | F#4:h:te | r:w')
bars('vc',33,'C#4:h:ss D4:h:se | E4:w | D4:h C#4:h:ts | C#4:w:te | r:h B3:h | A3:h G3:h | E3:w | B2+B3:w:ts | B2+B3:h:te | r:w')
bars('cb',33,'B2:w:te | A2:w | F#2:w:ts | F#2:w:te | r:w | r:w | E3:w | B2:w:ts | B2:h:te | r:w')
for _p in ('v1','v2','va','vc','cb'):
    wedge(_p,35,'diminuendo'); wedge(_p,35,'stop',16)
    wedge(_p,36,'crescendo'); wedge(_p,36,'stop',16); dynamics(_p,36,'f',16)
    dynamics(_p,40,'sfp'); wedge(_p,40,'crescendo'); wedge(_p,41,'stop',8); dynamics(_p,41,'f',8)
    for _m in (40,41):
        for _event in data[_p][_m][1]:
            if _event.get('dur',0): _event['trem']=3
words('v1',37,'div.'); dynamics('v1',37,'mp')
for _p in ('va','vc'): dynamics(_p,37,'mf',8)
dynamics('v2',38,'mp'); dynamics('cb',39,'mp')
for _p in ('v1','v2'):
    wedge(_p,38,'crescendo'); wedge(_p,39,'stop',16)
for _p in ('va','vc','cb'):
    wedge(_p,39,'crescendo'); wedge(_p,39,'stop',16)
for _p in ('v2','va','vc'): words(_p,40,'div.')
# PDF 156 first system: m43–45
for _p in ('v1','v2','va','vc','cb'):
    bars(_p,43,'r:w | r:w')
for _p,_pair in [('v1','B4:s:ss C5:s:se'),('v2','E4:s:ss E#4:s:se'),('va','B3:s:ss C4:s:se')]:
    put(_p,45,'r:h r:q r:e '+_pair); dynamics(_p,45,'f',14)
for _p in ('v1','v2'): words(_p,45,'unis.',14)
for _p in ('vc','cb'): put(_p,45,'r:w')
# PDF 156 system 1, mm46–47.
bars('v1',46,'C#5:h D5:h | E#5:h F#5:q E#5:s:ss E5:s D#5:s D5:s:se')
bars('v2',46,'F#4:h G4:h | C5:h C#5:q A#4:s:ss A4:s G#4:s G4:s:se')
bars('va',46,'C#4:h D4:h | E#4:h F#4:q E#4:s:ss E4:s D#4:s D4:s:se')
for _p in ('vc','cb'):
    for _m in (46,47):
        put(_p,_m,'E2:s:ss F#2:e:se E2:s:ss F#2:e:se E2:s:ss F#2:s:se r:s E2:s:ss F#2:e:se '+('r:q' if _m==46 else 'G2:q'))
    dynamics(_p,46,'f')
words('vc',46,'unis.')
# PDF 156 system 2: mm48–52; final sixteenths on strings are new attacks.
for _p,_first,_next,_pickup,_last in [
    ('v1','C#5:h D5:h','E#5:h F#5:h','B4:s:ss C5:s:se','E#5:h:ss F#5:q:se E#5:s:ss E5:s D#5:s D5:s:se'),
    ('v2','F#4:h G4:h','C5:h C#5:h','E4:s:ss E#4:s:se','C5:h:ss C#5:q:se A#4:s:ss A4:s G#4:s G4:s:se'),
    ('va','C#4:h D4:h','E#4:h F#4:h','B3:s:ss C4:s:se','E#4:h:ss F#4:q:se E#4:s:ss E4:s D#4:s D4:s:se')]:
    bars(_p,48,' | '.join([_first,_next,'r:h r:q r:e '+_pickup,_first,_last]))
    dynamics(_p,50,'f',14)
for _p in ('vc','cb'):
    for _m in (48,49,51,52):
        _a='E2:s:ss F#2:e:se E2:s:ss F#2:e:se E2:s:ss F#2:s:se r:s '
        _b='E2:s:ss F#2:e:se '+('r:q' if _m in (48,51) else 'G2:q')
        if _m==49: _b='G2:e A2:s:ts A2:e:te A2:e'
        put(_p,_m,_a+_b)
    put(_p,50,'r:w'); dynamics(_p,51,'f')
# Source PDF 157: three septuplets at m54 move into the upper octave in m55.
for _p,_a,_b,_run,_c,_d in [
('v1','C#5:h D5:h','E#5:h:ss F#5:q:se','C#5:s:ss D#5:s E5:s F#5:s G#5:s A5:s B5:s:se','C#6:h D6:h','E#6:h F#6:q E#6:s E6:s D#6:s D6:s'),
('v2','F#4:h G4:h','C5:h:ss C#5:q:se','F#4:s:ss G#4:s A4:s B4:s C#5:s D5:s E5:s:se','F#5:h G5:h','C6:h:ss C#6:q:se A#5:s:ss A5:s G#5:s G5:s:se'),
('va','C#4:h D4:h','E#4:h:ss F#4:q:se','C#4:s:ss D#4:s E4:s F#4:s G#4:s A4:s B4:s:se','C#5:h D5:h','E#5:h:ss F#5:q:se E#5:s:ss E5:s D#5:s D5:s:se')]:
    put(_p,53,_a); put(_p,54,join(seq(_b),sept(_run))); bars(_p,55,_c+' | '+_d)
for _p in ('vc','cb'):
    _a='E2:s:ss F#2:e:se E2:s:ss F#2:e:se E2:s:ss F#2:s:se r:s '
    for _m,_b in [(53,'E2:s:ss F#2:e:se r:q'),(54,'G2:e:ss A2:s:se B2:s:ss A2:s G2:s F#2:s:se'),(55,'E2:s:ss F#2:e:se r:q'),(56,'E2:s:ss F#2:e:se G2:q')]:
        put(_p,_m,_a+_b)
    dynamics(_p,55,'f')
# PDF 158, m57–62. m59 cancels all three key-signature sharps.
for _p,_a,_b,_c,_d,_run,_e,_f in [
 ('v1','C#6:h D6:h','E#6:h F#6:h','F#5:h F5:h','E5:h:ss Eb5:q:se','C#5:s:ss D#5:s E5:s F#5:s G#5:s A5:s B5:s:se','C#6:h:acc C6:h:acc','B5:h:acc Bb5:h:acc'),
 ('v2','F#5:h G5:h','C6:h C#6:h','Bb4:h A4:h','G#4:h:ss G4:q:se','F#4:s:ss G#4:s A4:s B4:s C#5:s D5:s E5:s:se','F5:h:acc E5:h:acc','Eb5:h:acc D5:h:acc'),
 ('va','C#5:h D5:h','E#5:h F#5:h','C#4:h C4:h','B3:h:ss Bb3:q:se','C#4:s:ss D#4:s E4:s F#4:s G#4:s A4:s B4:s:se','G#4:h:acc G4:h:acc','F#4:h:acc F4:h:acc')]:
    bars(_p,57,' | '.join([_a,_b,_c])); put(_p,60,join(seq(_d),sept(_run))); bars(_p,61,_e+' | '+_f); dynamics(_p,59,'f')
for _p in ('vc','cb'):
    _a='E2:s:ss F#2:e:se E2:s:ss F#2:e:se E2:s:ss F#2:s:se r:s '
    put(_p,57,_a+'E2:s:ss F#2:e:se r:q'); put(_p,58,_a+'G2:e A2:s:ts A2:e:te A2:e')
    bars(_p,59,'F2:h F#2:h | G2:h A2:h | F2:h:acc F#2:h:acc | G2:h:acc A2:h:acc')
dynamics('vc',59,'f')
# PDF 159, two systems mm63–70. Contrabass is omitted on both systems.
bars('v1',63,'E5:w:ts | E5:w:te:ts | E5:w:te:ts | E5:w:te | A5:w:ts | A5:h:te G5:h:ts | G5:h:te F5:h:ts | F5:h:te E5:h')
bars('v2',63,'A4:w:ts | A4:w:te:ts | A4:w:te:ts | A4:w:te | D5:w:ts | D5:w:te | C#5:w:ts | C#5:w:te')
bars('va',63,'G4:w | F4:w:ts | F4:h:te E4:h:ts | E4:h:te G4:h:ts | G4:w:te | A4:w | A4:w:ts | A4:w:te')
bars('vc',63,'r:w | r:w | r:w | r:h D4:h:ts | D4:h:te C#4:h:ts | C#4:w:te | G4:w:ts | G4:w:te')
for _m in range(63,71): put('cb',_m,'r:w')
for _p in ('v1','v2','va'):
    dynamics(_p,63,'mp'); wedge(_p,65,'crescendo'); wedge(_p,66,'stop',16); dynamics(_p,67,'mf')
wedge('vc',66,'crescendo',8); wedge('vc',66,'stop',16); dynamics('vc',67,'mf')
# PDF 160, mm71–76
bars('v1',71,'E5:h D5:h:ts | D5:h:te C#5:h:ts | C#5:h:te C5:h:ts | C5:h:te Bb4:h:ts | Bb4:h:te A4:h | F5:h E5:h')
bars('v2',71,'A4:w:ts | A4:h:te:ts A4:e:te G4:e:ss E4:e C#4:e:se | A4:w:ts | A4:w:te | G4:w | C#5:w')
bars('va',71,'F4:w:ts | F4:h:te:ts F4:e:te E4:e:ss C#4:e Bb3:e:se | D4:w:ts | D4:w:te | G#3+C#4:w | G4:w')
bars('vc',71,'C#4:w:ts | C#4:h:te:ts C#4:e:te Bb3:e:ss G3:e E3:e:se | G3:w:ts | G3:w:te | A2:e:st C#3:e:st E3:e:st F3:e:st E3:e:st C#3:e:st A2:e:st C#3:e:st | E3:e:st F3:e:st E3:e:st C#3:e:st A2:e:st C#3:e:st E3:e:st F3:e:st')
bars('cb',71,'G3:w | F3:w | E3:w | Eb3:w | D3:w | C#3:w')
for _p in ('v1','v2','va','vc','cb'): dynamics(_p,71,'mf')
words('va',75,'div.'); words('va',76,'unis.')
# PDF 161 mm77–81. Tenor clef at beat 3 m80, back to bass after m81.
bars('v1',77,'G5:h F5:h | Bb5:h Ab5:h | C6:h:acc Bb5:h:acc | B5:h:acc C6:h:acc | E6:w:acc:tr')
bars('v2',77,'C5:w | Eb5:w | F#5:w:acc | G5:h:acc Ab5:h:acc | C6:w:acc:tr')
bars('va',77,'F#4:w | A4:w | C5:h:acc C#5:h:acc | D5:h:acc Eb5:h:acc | C5:w:acc:tr')
bars('vc',77,'A2:e:st C#3:e:st E3:e:st F3:e:st E3:e:st C#3:e:st A2:e:st C#3:e:st | E3:e:st F3:e:st E3:e:st C#3:e:st A2:e:st C#3:e:st E3:e:st F3:e:st | A3:e:st C#4:e:st E4:e:st F4:e:st E4:e:st C#4:e:st A3:e:st C#4:e:st | E4:e:st F4:e:st E4:e:st C#4:e:st A4:h | C5:w:acc:tr')
data['vc'][80][1].insert(4,{'clef':'C4','dur':0})
data['vc'][81][1].append({'clef':'F4','dur':0})
bars('cb',77,'C3:w | Bb2:w | A2:h. G2:q:ts | G2:h:te F2:h:ts | F2:w:te')
for _p in ('v1','v2','va','vc'):
    dynamics(_p,81,'sfp'); wedge(_p,81,'crescendo'); wedge(_p,81,'stop',16); dynamics(_p,81,'f',16)
# Printed return J/K verified against PDF pp162–164 (not assumed score repeats).
# Copy only notated durations/notes: previous div./unis. directions must not propagate.
for _p in ('v1','v2','va','vc','cb'):
    for _m in (82,83,84,94): put(_p,_m,'r:w')
    put(_p,95,'r:h')
    for _dst,_src in [(85,45),(86,46),(87,47),(88,53),(89,54),(90,55),(91,56),(92,57),(93,58)]:
        put(_p,_dst,[e for e in data[_p][_src][1] if 'pitch' in e])
for _p in ('v1','v2','va'): dynamics(_p,85,'f',14)
for _p in ('vc','cb'):
    dynamics(_p,86,'f');dynamics(_p,90,'f')
put('v1',91,'E#6:h:ss F#6:q:se E#6:s:ss E6:s D#6:s D6:s:se')
# PDF 165–166 mm96–104
for _p,_o,_t in [('v1',5,'G6'),('v2',5,'B5'),('va',4,'G5')]:
    _ex=_o+1
    bars(_p,96,f'G{_o}:h. G{_o}:s:ss A{_o}:s B{_o}:s C{_ex}:s:se | D{_ex}:w | D{_ex}:w | C{_ex}:h G{_o}:h | {_t}:w:ts | {_t}:w:te')
    dynamics(_p,96,'f')
bars('v1',102,'F6:w | E6:h C6:h')
bars('v2',102,'A5:w | G5:h E5:h')
bars('va',102,'F5:w | E5:h C5:h')
bars('vc',96,'G2:h D3:h | A3:h G3:h | G2:h D3:h | C4:h G3:h | G2:h D3:h | A3:h G3:h | G2:h D3:h | C4:h G3:h')
bars('cb',96,'G2:w:ts | G2:w:te | G2:w | G2:w | G2:w:ts | G2:w:te | G2:w | G2:w | G2:w')
dynamics('vc',96,'f'); dynamics('cb',96,'f')
for _p,_seq in [('v1','Bb4 Eb4 G4 Bb4 Eb5 G4 Bb4 Eb5 G5 Bb4 Eb5 G5 Bb5 Eb5 G5 Bb5'),('v2','G4 Bb3 Eb4 G4 Bb4 Eb4 G4 Bb4 Eb5 G4 Bb4 Eb5 G5 Bb4 Eb5 G5'),('va','Eb4 G3 Bb3 Eb4 G4 Bb3 Eb4 G4 Bb4 Eb4 G4 Bb4 Eb5 G4 Bb4 Eb5')]:
    put(_p,104,' '.join(z+':s' for z in _seq.split()));words(_p,104,'détaché')
put('vc',104,'G2:e G2:e Eb3:e Eb3:e Bb3:e Bb3:e Eb3:e Eb3:e')
for _ev in data['vc'][104][1]: _ev['trem']=1
words('vc',104,'détaché')
# PDF 167 mm105–108. Four-note broken triads, written in overlapping groups.
def _arps(_p,_m,_line):
    put(_p,_m,' '.join(z+':s' for z in _line.split()))
for _p,_down,_up,_down2,_in in [
('v1','Eb6 Bb5 G5 Eb5 Bb5 G5 Eb5 Bb4 G5 Eb5 Bb4 G4 Eb5 Bb4 G4 Eb4','C5 F4 A4 C5 F5 A4 C5 F5 A5 C5 F5 A5 C6 F5 A5 C6','F6 C6 A5 F5 C6 A5 F5 C5 A5 F5 C5 A4 F5 C5 A4 F4','E5:s:ss F#5:s:se Bb5:s:ss C6:s D6:s F6:s:se'),
('v2','Bb5 G5 Eb5 Bb4 G5 Eb5 Bb4 G4 Eb5 Bb4 G4 Eb4 Bb4 G4 Eb4 Bb3','A4 C4 F4 A4 C5 F4 A4 C5 F5 A4 C5 F5 A5 C5 F5 A5','C6 A5 F5 C5 A5 F5 C5 A4 F5 C5 A4 F4 C5 A4 F4 C4','F4:s:ss G4:s:se Bb4:s:ss C5:s D5:s F5:s:se'),
('va','G5 Eb5 Bb4 G4 Eb5 Bb4 G4 Eb4 Bb4 G4 Eb4 Bb3 G4 Eb4 Bb3 G3','F4 A3 C4 F4 A4 C4 F4 A4 C5 F4 A4 C5 F5 A4 C5 F5','A5 F5 C5 A4 F5 C5 A4 F4 C5 A4 F4 C4 A4 F4 C4 A3','F3:s:ss G3:s:se Bb3:s:ss C4:s D4:s F4:s:se')]:
    _arps(_p,105,_down);_arps(_p,106,_up);_arps(_p,107,_down2)
    put(_p,108,'r:h r:e '+_in); dynamics(_p,108,'f',10)
put('vc',105,'G2:e G2:e Eb3:e Eb3:e Bb3:e Bb3:e Eb3:e Eb3:e')
put('vc',106,'G2:e G2:e F3:e F3:e C4:e C4:e F3:e F3:e')
put('vc',107,'G2:e G2:e F3:e F3:e C4:q F4:q')
for _m in (105,106,107):
    for _ev in data['vc'][_m][1]:
        if _ev['type']=='eighth': _ev['trem']=1
put('vc',108,'r:w')
bars('cb',105,'G2:h G2:h | G2:w | G2:w | r:w')
# PDF 168, M mm109–112; 2 flats. Cb omitted.
bars('v1',109,'G6:e:acc r:e G6:q r:h | r:h r:e G5:e D6:e C6:e:ts | C6:h:te:ts C6:e:te Bb5:e A5:e G5:e:ts | G5:h:te:ts G5:e:te F5:s:ss G5:s:se Bb5:s:ss C6:s D6:s F6:s:se')
bars('v2',109,'G5:e:acc r:e G5:q r:h | r:h r:e Bb4:e F5:e E5:e:ts | E5:h:te:ts E5:e:te D5:e C5:e Eb5:e:ts | Eb5:h:te:ts Eb5:e:te F4:s:ss G4:s:se Bb4:s:ss C5:s D5:s F5:s:se')
bars('va',109,'G4:e:acc r:e G4:q r:h | r:h r:e Bb4:e F5:e E5:e:ts | E5:h:te:ts E5:e:te D5:e C5:e Eb5:e:ts | Eb5:h:te:ts Eb5:e:te F3:s:ss G3:s:se Bb3:s:ss C4:s D4:s F4:s:se')
bars('vc',109,'G2:e:st G2:e:st D3:e:st D3:e:st B3:e:st B3:e:st D3:e:st Bb2:e:ts | Bb2:e:te Bb2:e:st F3:e:st F3:e:st C4:e:st C4:e:st F3:e:st F3:e:st | C3:e:st C3:e:st G2:e:st G2:e:st E3:e:st C3:e:st G2:e:st Eb2:e:ts | Eb2:e:te Eb2:e:st Bb2:e:st Bb2:e:st G3:e:st G3:e:st F3:s:ss D3:s C3:s Bb2:s:se')
for _m in range(109,113):put('cb',_m,'r:w')
# PDF pp169–170 mm113–120. Bass remains on printed bar rests.
for _p in ('v1','v2','va','vc'):
    put(_p,113,[e for e in data[_p][109][1] if 'pitch' in e])
for _p,_o in [('v1',4),('v2',4),('va',3)]:
    put(_p,114,'r:w'); put(_p,115,'r:w')
    put(_p,116,f'r:q r:e F{_o}:s G{_o}:s Bb{_o}:s G{_o}:s Bb{_o}:s C{_o+1}:s D{_o+1}:s C{_o+1}:s D{_o+1}:s F{_o+1}:s')
    words(_p,116,'détaché',6)
for _p,_o in [('v1',5),('v2',5),('va',4)]:
    bars(_p,117,f'G{_o}:h.:ts G{_o}:e:te F{_o}:e:ts | F{_o}:w:te | E{_o}:h.:ts E{_o}:e:te Eb{_o}:e:ts')
for _p,_a in [('v1','F5 G5 Bb5 G5 Bb5 C6 D6 C6 D6 F6'),('v2','F4 G4 Bb4 G4 Bb4 C5 D5 C5 D5 F5'),('va','C4 D4 F4 D4 F4 G4 Bb4 G4 Bb4 C5')]:
    put(_p,120,('Eb4' if _p=='va' else 'Eb5')+':q.:te '+' '.join(z+':s' for z in _a.split()))
for _m in (114,118): put('vc',_m,[e for e in data['vc'][110][1] if 'pitch' in e])
put('vc',114,'Bb2:e:te Bb2:e:st F3:e:st F3:e:st C4:e:st C4:e:st F3:s E3:s D3:s Bb2:s')
for _m in (115,119): put('vc',_m,'C3:e:st C3:e:st G2:e:st G2:e:st E3:e:st E3:e:st G2:e:st Eb2:e:ts')
for _dst,_src in ((116,112),(117,109),(120,112)): put('vc',_dst,[e for e in data['vc'][_src][1] if 'pitch' in e])
for _m in range(113,121):put('cb',_m,'r:w')
# PDF 171–172 mm121–132. N starts m125, violin entrance m128.
bars('v1',121,'G6:h.:ts G6:e:te F6:e:ts | F6:w:te | E6:e:acc r:e C6:h.:ts:acc | C6:w:te')
bars('v2',121,'G5:h.:ts G5:e:te Bb5:e:ts | Bb5:w:te | G5:e:acc r:e C5:h.:ts:acc | C5:w:te')
bars('va',121,'D5:h.:ts D5:e:te D5:e:ts | D5:w:te | C5:e:acc r:e C4:h.:ts:acc | C4:w:te')
for _dst,_src in ((121,109),(122,110)):put('vc',_dst,[e for e in data['vc'][_src][1] if 'pitch' in e])
bars('vc',123,'C3:e:acc r:e C2:h.:ts:acc | C2:w:te')
bars('cb',121,'r:w | r:w | C4:e:acc r:e C3:h.:ts:acc | C3:w:te')
for _p in ('v1','v2','va','vc','cb'):
    for _m in (125,126,127):put(_p,_m,'r:w')
for _p in ('v1','v2'):
    bars(_p,128,'r:h r:q Bb5:s:ss C6:s D6:s F6:s:se | G6:w:ts:acc | G6:w:te:ts | G6:w:te:ts | G6:h.:te F6:s:ss D6:s C6:s Bb5:s:se')
    dynamics(_p,128,'f',12);dynamics(_p,129,'sfp')
    wedge(_p,131,'crescendo');wedge(_p,132,'stop',12);dynamics(_p,132,'f',12)
for _p,_o in [('va',5),('vc',4),('cb',4)]:
    for _m in (128,129,130,131): put(_p,_m,'r:w')
    put(_p,132,f'r:h r:q F{_o}:s:ss D{_o}:s C{_o}:s Bb{_o-1}:s:se')
    dynamics(_p,132,'f',12)
# PDF 173–174 mm133–141. Upper three staffs in octaves; bass instruments share written notes.
for _p,_o in [('v1',5),('v2',5),('va',4)]:
    bars(_p,133,f'G{_o}:e:st G{_o}:e:st F{_o}:e:st F{_o}:e:st E{_o}:e.:st Eb{_o}:s r:e D{_o}:e:st | r:e G{_o-1}:e:st Bb{_o-1}:e:st G{_o-1}:e:st Db{_o}:e C{_o}:s:ss Bb{_o-1}:s:se r:s G{_o-1}:s:ss F{_o-1}:e:se | r:e G{_o}:e:st Bb{_o}:e:st G{_o}:e:st Db{_o+1}:s:ss D{_o+1}:s F{_o+1}:s:se Db{_o+1}:s:st r:s C{_o+1}:s:ss Bb{_o}:e:se | r:e G{_o}:e:st F{_o}:s:ss Db{_o}:s:se C{_o}:e:st Bb{_o-1}:e:st G{_o-1}:s:ss Bb{_o-1}:s:se r:s C{_o}:e.:st | r:h')
    dynamics(_p,133,'f')
for _p in ('vc','cb'):
    bars(_p,133,'G3:e:st r:e B3:e:st r:e C4:e.:st Db4:s:st r:e D4:e:st | r:e G3:e:st E3:e:st r:e E3:e.:st F3:s:st r:e F#3:e:st | G3:e:st r:e B3:e:st r:e C4:e.:st Db4:s:st r:e D4:e:st | r:e G4:e:st E4:e:st r:e F4:e.:st E4:s:st r:e D4:e:st | r:h | r:w')
for _p,_o in [('v1',4),('v2',3)]:
    put(_p,138,join(seq('r:h'),sext(f'B{_o}:s:ss C{_o+1}:s D{_o+1}:s E{_o+1}:s F{_o+1}:s G{_o+1}:s'),sext(f'A{_o+1}:s B{_o+1}:s C{_o+2}:s D{_o+2}:s E{_o+2}:s F{_o+2}:s:se')))
    dynamics(_p,138,'f',8)
put('va',138,join(seq('r:h r:q'),sext('A3:s:ss B3:s C4:s D4:s E4:s F4:s:se')));dynamics('va',138,'f',12)
for _p,_pitch in [('v1','G6'),('v2','G5'),('va','G4')]: bars(_p,139,_pitch+':e:acc r:e r:q r:h | r:w | r:w')
bars('vc',139,'G2:q:ss D3:q:se B3:q:ss D3:e:se F2:e:ts | F2:q:te:ss D3:q:se Bb3:q:ss D3:q:se | E2:q:ss Bb2:q:se G3:q:ss Bb2:e:se Eb2:e')
dynamics('vc',139,'f')
for _m in (139,140,141): put('cb',_m,'r:w')
# PDF 175–177 mm142–155: P and Q vary the earlier entries, then R reprises L in a different key signature.
data['vc'][141][1][-1]['tie_start']=True
for _p in ('v1','v2','va'):
    for _dst,_src in [(142,116),(143,117),(144,118),(145,119),(146,120),(147,121),(148,122)]:
        put(_p,_dst,[e for e in data[_p][_src][1] if 'pitch' in e])
bars('v1',149,'E6:h.:ts E6:e:te Eb6:e:ts | Eb6:q.:te D6:s C6:s Bb5:s G5:s F5:s D5:s C5:s D5:s F5:s Bb5:s')
bars('v2',149,'G5:h.:ts G5:e:te G5:e:ts | G5:q.:te G5:s F5:s D5:s C5:s Bb4:s G4:s F4:s G4:s Bb4:s D5:s')
bars('va',149,'C5:h.:ts C5:e:te Bb4:e:ts | Bb4:q.:te D5:s C5:s Bb4:s G4:s F4:s D4:s C4:s D4:s F4:s Bb4:s')
put('vc',142,'Eb2:e:te Eb2:e Bb2:e Bb2:e G3:e G3:e F3:s D3:s C3:s Bb2:s')
for _ev in data['vc'][142][1][:6]:_ev['trem']=1
for _start in (143,147):
    bars('vc',_start,'G2:e:st G2:e:st D3:e:st D3:e:st B3:e:st A3:e:st G3:e:st Bb2:e:ts | Bb2:e:te Bb2:e:st F3:e:st F3:e:st D4:e:st C4:e:st Bb3:e:st F3:e:st | C3:e:st C3:e:st G2:e:st G2:e:st E3:e:st D3:e:st C3:e:st Eb2:e:ts | Eb2:e:te Eb2:e:st Bb2:e F3:e G3:s F3:s D3:s C3:s Bb2:s G2:s F2:s D2:s')
for _m in range(142,151):put('cb',_m,'r:w')
for _p in ('v1','v2','va','vc','cb'):
    for _dst in range(151,156):
        put(_p,_dst,[e for e in data[_p][_dst-55][1] if 'pitch' in e])
dynamics('cb',151,'f')
# PDF 178–180 mm156–168. R reprises earlier arpeggiated textures.
for _p in ('v1','v2','va','vc','cb'):
    for _dst in range(156,163):
        put(_p,_dst,[e for e in data[_p][_dst-55][1] if 'pitch' in e])
    if _p!='cb':words(_p,159,'détaché')
for _m in range(163,169):
    _odd=_m%2
    for _p,_triples in [('v1',(('B4 G4 A4','B4 G4 A4') if _odd else ('F#4 G4 E4','F#4 G4 A4'))),('v2',(('E4 C4 D4','E4 C4 D4') if _odd else ('B3 C4 A3','B3 C4 D4')))]:
        _g=[]
        for _trip in _triples:
            _x,_y,_z=_trip.split();_g+=tri(f'{_x}:q:ss {_y}:q {_z}:q:se')
        put(_p,_m,_g)
    _s='E4 G4 B4 C5 B4 G4 E4 G4' if _odd else 'B4 C5 B4 G4 E4 G4 B4 C5'
    put('va',_m,' '.join(z+':e:st' for z in _s.split()))
for _p,_pitch in [('vc','C2'),('cb','C3')]:
    bars(_p,163,' | '.join([_pitch+':w:ts',_pitch+':w:te:ts',_pitch+':w:te:ts',_pitch+':w:te','r:w','r:w']))
for _p in ('v1','v2'):dynamics(_p,163,'mp')
for _p in ('va','vc','cb'):dynamics(_p,163,'mf')
# PDF 181–183, mm169–183. Source staff scans confirm uninterrupted triplets until U where registers change.
for _m in range(169,179):
    for _p in ('v1','v2','va'):
        put(_p,_m,[e for e in data[_p][163 if _m%2 else 164][1] if 'pitch' in e])
for _p in ('v1','v2'): dynamics(_p,171,'mp')
for _p in ('va','vc','cb'):
    if _p=='va':dynamics(_p,171,'mf')
for _p in ('v1','v2','va'):
    wedge(_p,178,'crescendo');wedge(_p,178,'stop',16)
bars('vc',169,'r:w | r:w | C3:q:st C3:q:st C3:q:st C3:q:st | C3:q:st C3:q:st C3:q:st C3:q:st | D2:q:st D2:q:st D2:q:st D2:q:st | D2:q:st D2:q:st D2:q:st D2:q:st | r:h G4:h | F#4:h D4:h | A3:h G3:h | D4:h F#3:h:ts')
bars('cb',169,'r:w | r:w | C3:w:ts | C3:w:te | D3:w:ts | D3:w:te | E3:w:ts | E3:w:te | F#3:w:ts | F#3:w:te')
dynamics('vc',171,'mf');dynamics('cb',171,'mf');dynamics('vc',175,'mf',8);words('vc',175,'cantabile',8)
for _m in range(179,184):
    for _p,_seq1,_seq2 in [('v1',('B4 G5 A5' if _m==179 else 'B5 G5 A5'),'B5 G5 A5'),('v2',('E4 C5 D5' if _m==179 else 'E5 C5 D5'),'E5 C5 D5')]:
        if not _m%2:_seq1,_seq2=('F#5 G5 E5','F#5 G5 A5') if _p=='v1' else ('B4 C5 A4','B4 C5 D5')
        _g=[]
        for _s in (_seq1,_seq2):
            _x,_y,_z=_s.split(); _g+=tri(f'{_x}:q:ss {_y}:q {_z}:q:se')
        put(_p,_m,_g)
    put('va',_m,[e for e in data['va'][163 if _m%2 else 164][1] if 'pitch' in e])
for _p in ('v1','v2','va'):dynamics(_p,179,'mf')
bars('vc',179,'F#3:h:te E3:h:ts | E3:w:te | D2:q:st D2:q:st D2:q:st D2:q:st | D2:q:st D2:q:st D2:q:st D2:q:st | E2:q:st E2:q:st E2:q:st E2:q:st')
bars('cb',179,'C3:w:ts | C3:w:te | D3:w:ts | D3:w:te | E3:w:ts')
# PDF184–185, mm184–194; continuous upper string ostinati, low strings in pairs.
for _m,_lo in zip(range(184,195),'E2 F#2 F#2 C3 C3 D2 D2 E2 E2 F#2 F#2'.split()):
    for _p in ('v1','v2','va'):
        put(_p,_m,[e for e in data[_p][181 if _m%2 else 180][1] if 'pitch' in e])
    put('vc',_m,' '.join([_lo+':q:st']*4))
    _cb={'C3':'C3','D2':'D3','E2':'E3','F#2':'F#2'}[_lo]
    put('cb',_m,_cb+(':w:ts' if _m%2 else ':w:te'))
for _p in ('v1','v2','va','vc','cb'):
    dynamics(_p,187,'mf');words(_p,188,'poco a poco cresc.')
# PDF186, the two isolated strings systems m195–207.
bars('v1',195,'D6:w:ts | D6:w:te:ts | D6:w:te:ts | D6:w:te:ts | D6:w:te | B5:w:ts | B5:w:te')
for _p,_pitch in [('v2','E5'),('va','D5')]:
    bars(_p,195,' | '.join(['r:w']*5+[_pitch+':w:ts',_pitch+':w:te']))
for _p,_pairs in [('v1',['E5+A5','F#5+G5','D5+F#5']),('v2',['D5','D5','A4']),('va',['C5','B4','G4'])]:
    bars(_p,202,' | '.join(_pitch+suffix for _pitch in _pairs for suffix in (':w:ts',':w:te')))
for _p in ('vc','cb'):bars(_p,195,' | '.join(['r:w']*13))
dynamics('v1',195,'p');words('v1',195,'subito')
for _p in ('v1','v2','va'):dynamics(_p,200,'p')
words('v1',202,'div.')
# PDF187–188. Four slurred eighth-note triplets per bar, alternating bow direction.
for _m in range(208,218):
    for _p in ('v1','v2','va'):
        if _p=='va':
            _normal='A3 B3 D4 F#4 D4 B3';_var='C4 D4 E4 F#4 E4 D4'
            _first=_var if _m in (212,213) else _normal
            _second=_normal
        else:
            _normal='F#4 G4 B4 D5 B4 G4';_var='F#4 G4 C5 D5 C5 G4'
            _first=_second=(_var if _m in (212,213) else _normal)
        _g=[]
        for _half in (_first,_second):
            _notes=_half.split()
            for _i in (0,3):
                _g+=tri(f'{_notes[_i]}:e:ss {_notes[_i+1]}:e {_notes[_i+2]}:e:se')
        put(_p,_m,_g)
for _p in ('vc','cb'):
    _lo={'vc':('D2','E2'),'cb':('D3','E3')}[_p]
    for _m,_n in [(208,_lo[0]),(209,_lo[0]),(210,_lo[1]),(212,'C3'),(214,'G2'),(215,'G2'),(216,_lo[0]),(217,_lo[0])]:
        put(_p,_m,' '.join([_n+':q:st']*4))
    _s= ('E2:q:st E2:q:st E2:e:st F#2:e:st G2:e:st B2:e:st' if _p=='vc' else 'E3:q:st E3:q:st E3:e:st F#3:e:st G3:e:st B2:e:st')
    put(_p,211,_s)
    put(_p,213,seq('C3:q:st C3:q:st')+tri('C3:e:ss E3:e D3:e:se')+tri('C3:e:ss B2:e A2:e:se'))
for _p in ('v1','v2','va','vc','cb'):
    dynamics(_p,208,'f');dynamics(_p,216,'f')
