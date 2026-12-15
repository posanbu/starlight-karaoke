# PDF 154–155; absent entries are verified full rests.
for p, s in [
 ('hn12','F#4+C#5:w:te | G#4+B4:w | G#4+C#5:w:ts | G#4+C#5:w:te'),
 ('hn34','E4+G#4:w:te | E4+B4:w | E#4+C#5:w:ts | E#4+C#5:w:te'),
 ('tu','B1:w:te | A1:w | F#1:w | F#1:w')]:
    bars(p,33,s)
    if p!='tu':
        wedge(p,35,'diminuendo',0)
        wedge(p,35,'stop',15)
    wedge(p,36,'crescendo',0)
    wedge(p,36,'stop',15)
    dynamics(p,36,'f',15)
for p in ['hn12','hn34']:
    bars(p,40,'r:h r:q F#4:q | F#5:h')
    dynamics(p,40,'ff',12)
    words(p,40,'a2; gliss.',12)
for p, pitches in [('tr1','G#5'),('tr23','G#4+C#5'),('tb','B3+F#4'),('bt','B2'),('tu','B1')]:
    bars(p,40,pitches+':w:ts | '+pitches+':h:te')
    dynamics(p,40,'sfp')
    wedge(p,40,'crescendo',1)
    wedge(p,41,'stop',7)
    dynamics(p,41,'f',7)
# PDF 156; m43–45, 48–49 full rests. m46–47 trill/fall indic.
for p, pits in [('tr1','D6'),('tr23','D#5+G#5'),('tb','E4+F#4')]:
    bars(p,46,pits+':w:ts | '+pits+':h:te r:h')
    dynamics(p,46,'f')
    if p!='tb': words(p,46,'Color Trill')
for p in ('hn12','hn34'):
    bars(p,50,'r:h r:q r:e F#4:s G4:s | G#4:h A4:h | B#4:h C#5:q B#4:s B4:s A#4:s A4:s')
    dynamics(p,50,'f',14)
    words(p,50,'a2; marc.',14)
for p,pits in [('bt','F#2'),('tu','F#1')]:
    bars(p,51,pits+':w')
    dynamics(p,51,'f')
# Source p153→154 visually connects both voices; written upper B4→C#5 is not a tie.
data['hn12'][33][1][0]['tie_stop_pitches']={'F#4'}
# PDF 157.
for p in ('hn12','hn34'):
    bars(p,53,'G#4:h A4:h | B#4:h C#5:h | r:q G#4:q E5:q D5:q | G4+G5:h G#4+G#5:h')
bars('tr23',55,'D#4:h E4:h | F##4:h G#4:h')
bars('tb',55,'C#3:h D3:h | E#3:h F#3:h')
for p in ('tr23','tb'):
    dynamics(p,55,'f')
    words(p,55,'a2')
for m in (53,55):
    put('bt',m,'F#2:w')
    put('tu',m,'F#1:w')
# PDF 158; notes transcribed at written pitch.
for p in ('hn12','hn34'):
    put(p,57,join(seq('B4:h'),tri('A4:q F#4:q D4:q')))
    put(p,58,join(tri('E4:q G4:q B#4:q'),seq('C#5:h')))
bars('hn12',59,'G#4+C#5:h G4+C5:h | F#4+B4:h F4+Bb4:h | Eb5+G#5:h D5+G5:h | C#5+F#5:h C5+F5:h')
bars('hn34',59,'F#4+C#5:h E4+C5:h | Eb4+B4:h D4+Bb4:h | C5+G#5:h B4+G5:h | Bb4+F#5:h A4+F5:h')
bars('tr1',57,'C#5:h E5:h | F##5:h G#5:h | r:w | r:w | Bb5:h A5:h | G#5:h G5:h')
bars('tr23',57,'D#4:h E4:h | F##4:h G#4:h | r:w | r:w | E b5+G5:h D#5+F#5:h | C#5+F5:h C5+E5:h'.replace('E b','Eb'))
bars('tb',57,'C#3:h D3:h | E#3:h F#3:h | F2:h F#2:h | G2:h A2:h | F2:h F#2:h | G2:h A2:h')
bars('bt',57,'F#2:w | r:w | F2:h F#2:h | G2:h A2:h | F2:h F#2:h | G2:h A2:h')
bars('tu',57,'F#1:w | r:w | F1:h F#1:h | G1:h A1:h | F1:h F#1:h | G1:h A1:h')
for p in ('hn12','hn34','tb','bt','tu'): dynamics(p,59,'f')
for p in ('tr1','tr23'): dynamics(p,61,'f')
dynamics('tr1',57,'f')
# PDF 159 absent brass m63–70; PDF 160 m71–76.
for p in ('hn12','hn34'):
    bars(p,71,'E4+B4:w:ts | E4+B4:q:te r:q r:h')
    words(p,71,'gestopft')
    dynamics(p,71,'f')
    wedge(p,71,'diminuendo',1)
    wedge(p,72,'stop',0)
    dynamics(p,72,'p')
for p in ('tb','bt'):
    bars(p,71,'G3:w | F3:w | E3:w | Eb3:w | D3:w | C#3:w')
    dynamics(p,71,'f')
bars('tu',71,'G2:w | F2:w | E2:w | Eb2:w | D2:w | C#2:w')
dynamics('tu',71,'f')
bars('tr23',75,'E4:w | D#4:w')
dynamics('tr23',75,'f')
words('tr23',75,'a2')
# PDF 161 m77–81.
for p in ('hn12','hn34'):
    put(p,77,join(seq('r:q r:e D4:e:ss'),tri('D5:q:se D5:q D5:q')))
    bars(p,78,'C#5:q Bb4:h E4:q:ts | E4:e:te G#4:e B4:e C5:e B4:e G#4:e E4:e G#4:e | B4:e C5:e B4:e G#4:e E5:h | Eb5+G5:w')
    words(p,77,'a2; open',6)
    dynamics(p,77,'f',6)
bars('tr1',79,'B4:h. A4:q:ts | A4:h:te G4:h:ts | G4:w:te')
bars('tr23',77,'D4:w | C4:w | B4:h. A4:q:ts | A4:h:te G4:h:ts | G4:w:te')
bars('tb',77,'C3:w | Bb2:w | A2+A3:h. G2+G3:q:ts | G2+G3:h:te F2+F3:h:ts | F2+F3:w:te')
bars('bt',77,'C3:w | Bb2:w | A2:h. G2:q:ts | G2:h:te F2:h:ts | F2:w:te')
bars('tu',77,'C2:w | Bb1:w | A1:h. G1:q:ts | G1:h:te F1:h:ts | F1:w:te')
dynamics('tr1',79,'f')
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu'):
    dynamics(p,80,'sfp',8)
    wedge(p,80,'crescendo',9)
    wedge(p,81,'stop',15)
    dynamics(p,81,'ff',15)
# PDF 162–164: m82–84 and 94–95 full rests.
for p in ('hn12','hn34'):
    bars(p,85,'r:h r:q r:e F#4:s G4:s | G#4:h A4:h | B#4:h C#5:q B#4:s B4:s A#4:s A4:s | G#4:h A4:h | B#4:h C#5:h | r:q G#4:q E5:q D5:q | G4+G5:h G#4+G#5:h')
    put(p,92,join(seq('B4:h'),tri('A4:q F#4:q D4:q')))
    put(p,93,join(tri('E4:q G4:q B#4:q'),seq('C#5:h')))
    dynamics(p,85,'f',14)
    words(p,85,'a2; marc.',14)
    words(p,92,'a2')
    wedge(p,93,'crescendo',0)
    wedge(p,93,'stop',15)
for m in (86,88,90,92):
    put('bt',m,'F#2:w')
    put('tu',m,'F#1:w')
dynamics('bt',86,'f')
dynamics('tu',86,'f')
bars('tr23',90,'D#4:h E4:h | F##4:h G#4:h | D#4+G#4:h E4+A4:h | F##4+D5:h G#4+D#5:h')
words('tr23',90,'2.')
bars('tb',90,'C#3+C#4:h D3+D4:h | E#3+E#4:h F#3+F#4:h | C#3+C#4:h D3+D4:h | E#3+E#4:h F#3+F#4:h')
for p in ('tr23','tb'): dynamics(p,90,'f')
bars('tr1',92,'C#5:h E5:h | F##5:h G#5:h')
dynamics('tr1',92,'f')
# PDF 165 m96–100. Ending ties m100 await m101.
for p in ('hn12','hn34'):
    m96=join(tri('r:e r:e D4:s D4:s'),tri('D4:e A3:e D4:e'),tri('A4:e D4:e A4:e'),tri('D5:e A4:e D5:e'))
    put(p,96,m96)
    put(p,97,join(tri('D5+F#5:q A4+E5:q F#4+D5:q'),tri('D5+F#5:e A4+E5:e F#4+D5:e'),tri('D5+F#5:e A4+E5:e F#4+D5:e')))
    put(p,98,join(tri('r:e r:e G4+C5:s G4+C5:s'),tri('G4+C5:e E4+G4:e G4+C5:e'),tri('C#5+E5:e C#5+E5:s C#5+E5:s C#5+E5:e'),tri('G4+C#5:e C#5+E5:e r:e')))
    put(p,99,'D5+G5:h B4:h')
    put(p,100,join(tri('r:e r:e D4:s D4:s'),tri('D4:e A3:e D4:e'),tri('A4:e D4:e A4:e'),tri('D5:e A4:e D5:e')))
    dynamics(p,96,'ff',3)
    words(p,96,'marc.',3)
    words(p,100,'a2')
for p,s in [('tr1','A5:w:ts | A5:w:te | G5:w | F#5:h D5:h | A5:w:ts'),
 ('tr23','C#5+E5:w:ts | C#5+E5:w:te | B4+E5:w | A4+D5:h F#4+A4:h | C#5+E5:w:ts'),
 ('tb','D4+G4:w:ts | D4+G4:w:te | D4+F4:w | C4+E4:h G3+C4:h | D4+G4:w:ts'),
 ('bt','G2:w:ts | G2:w:te | A3:w | G3:h E3:h | G2:w:ts'),
 ('tu','G1:w:ts | G1:w:te | G1:w | G1:h G1:h | G1:w:ts')]:
    bars(p,96,s)
    dynamics(p,96,'f')
    wedge(p,96,'diminuendo',1)
    wedge(p,97,'stop',0)
    dynamics(p,97,'mf')
# PDF 166 m101–104; cross-check similarly engraved groups on p165.
for p in ('hn12','hn34'):
    for m in (98,102):
        put(p,m,join(tri('r:e r:e G4+C5:s G4+C5:s'),tri('G4+C5:e E4+G4:e G4+C5:e'),tri('C#5+E5:e C#5+E5:s C#5+E5:s C#5+E5:e'),tri('C#5+E5:e A4+C#5:e C#5+E5:e')))
    put(p,101,join(tri('D5+F#5:q A4+E5:q F#4+D5:q'),tri('D5+F#5:e A4+E5:e F#4+D5:e'),tri('D5+F#5:e A4+E5:e F#4+D5:e')))
put('hn34',99,'B4+D5:h G4:h')
put('hn12',103,'D5+G5:h B4:h')
put('hn34',103,'B4+D5:h G4:h')
for p,s in [('tr1','A5:w:te | G5:w | F#5:h D5:h | r:h F5:h'),
 ('tr23','C#5+E5:w:te | B4+E5:w | A4+D5:h F#4+A4:h | r:h A4+C5:h'),
 ('tb','D4+G4:w:te | D4+F4:w | C4+E4:h G3+C4:h | r:h Cb4+Eb4:h'),
 ('bt','G2:w:te | A3:w | G3:h E3:h | r:h G2:h'),
 ('tu','G1:w:te | G1:w | G1:h G1:h | r:h G1:h')]:
    bars(p,101,s)
# PDF 167 m105–108.
for p,a,b in [('hn12','D4+F4:e F4+Bb4:e Bb4+D5:e','E4+G4:e G4+C5:e C5+E5:e'),('hn34','Bb3+F4:e D4+Bb4:e F4+D5:e','C4+G4:e E4+C5:e G4+E5:e')]:
    put(p,105,join(seq('r:q'),tri(a),seq('D5+F5:h' if p=='hn12' else 'Bb4+F5:h')))
    put(p,107,join(seq('r:q'),tri(b),seq('E5+G5:h' if p=='hn12' else 'C5+G5:h')))
    dynamics(p,105,'f',4)
bars('tr1',105,'C5:h F5:h | D5:w | G5:w | r:h r:q C4:s:ss D4:s E4:s G4:s:se')
bars('tr23',105,'F4+A4:h A4+C5:h | G4+B4:w | B4+D5:w | r:h r:q G3+C4:s:ss A3+D4:s C4+E4:s D4+G4:s:se')
bars('tb',105,'G3+Bb3:h Bb3+Db4:h | A3+C4:w | C4+F4:w | r:h r:q Bb2+D3:s:ss C3+E3:s D3+F#3:s F3+A3:s:se')
bars('bt',105,'G2:h G2:h | G2:w | G2:w')
bars('tu',105,'G1:h G1:h | G1:w | G1:w')
for p in ('tr1','tr23','tb','bt'):
    dynamics(p,107,'sfp')
    wedge(p,107,'crescendo',1)
    wedge(p,107,'stop',15)
    dynamics(p,107,'f',15)
for p in ('tr1','tr23','tb'): dynamics(p,108,'f',12)
# PDF 168 m109–112.
for p in ('hn12','hn34'):
    put(p,112,'r:q D4:q D5:h')
    words(p,112,'a2; gliss.',4)
    dynamics(p,112,'f',4)
bars('tr1',109,'A4:h.:ts A4:e:te C5:e:ts | C5:w:te | D5:h.:ts D5:e:te F5:e:ts | F5:h:te r:q C5:s:ss D5:s E5:s G5:s:se')
bars('tr23',109,'D4+G4:h.:ts D4+G4:e:te F4+B4:e:ts | F4+B4:w:te | G4+D5:h.:ts G4+D5:e:te B4+F5:e:ts | B4+F5:h:te r:q G4+C5:s:ss A4+D5:s B4+E5:s D5+G5:s:se')
bars('tb',109,'G3+B3:h.:ts G3+B3:e:te Bb3+D4:e:ts | Bb3+D4:w:te | E4+G4:h.:ts E4+G4:e:te F4+Ab4:e:ts | F4+Ab4:h:te r:q F3+B3:s:ss G3+C4:s A3+D4:s C4+F4:s:se')
for p,x,y,z,u,v in [('bt','F2','Bb2','C3','D3','Eb3'),('tu','F1','Bb1','C2','D2','Eb2')]:
    bars(p,109,f'{x}:e r:e {x}:e r:e r:e {x}:e r:e {y}:e | r:q {y}:e r:e r:e {y}:e r:q | {z}:e r:e {z}:e r:e r:e {z}:e {u}:e {v}:e | r:q {v}:e r:e {x}:e r:e {x}:e r:e')
    dynamics(p,109,'f')
for p in ('tr1','tr23','tb'):
    for m in (109,111):
        dynamics(p,m,'sfp')
        dynamics(p,m,'f',12)
        dynamics(p,m,'sfp',14)
# PDF 169 m113–116. Horns full rests.
for p,a,b,c,d,e in [('tr1','A5','G5','F#5','F5','G5'),('tr23','C#5+E5','C5+E5','A4+D5','A4+C5','B4+D5'),('tb','D4+G4','D4+F4','C4+E4','Bb3+Eb4','C4+F4')]:
    put(p,113,' '.join([a+':e']*7+[b+':e:ts']))
    put(p,114,' '.join([b+':e:te']+[b+':e']*4+[b+':s',b+':s','r:s',b+':e','r:s']))
    put(p,115,' '.join([c+':e']*7+[d+':e:ts']))
    put(p,116,' '.join([d+':e:te']+[d+':e']*5+[e+':e','r:e']))
for p,x,y,z,u,v in [('bt','F2','Bb2','C3','D3','Eb3'),('tu','F1','Bb1','C2','D2','Eb2')]:
    bars(p,113,f'{x}:e r:e {x}:e r:e r:e {x}:e r:e {y}:e | r:q {y}:e r:e r:e {y}:e r:q | {z}:e r:e {z}:e r:e r:e {z}:e {u}:e {v}:e | r:q {v}:e r:e {x}:e r:e {x}:e r:e')
# PDF 170 m117–120.
for p in ('hn12','hn34'):
    put(p,120,'r:q D4:q D5:h')
    words(p,120,'a2; gliss.',4)
    dynamics(p,120,'f',4)
bars('tr1',117,'r:q A5:h r:q | r:h r:q r:e B4:s:ss C5:s:se | D5:h.:ts D5:e:te F5:e:ts | F5:h:te r:q C5:s:ss D5:s E5:s G5:s:se')
bars('tr23',117,'r:q A4+A5:h r:q | r:h r:q r:e F#4+B4:s:ss G4+C5:s:se | A4+D5:h.:ts A4+D5:e:te C5+F5:e:ts | C5+F5:h:te r:q G4+C5:s:ss A4+D5:s B4+E5:s D5+G5:s:se')
bars('tb',117,'r:q G3+G4:h r:q | r:h r:q r:e A3+C4:s:ss Bb3+D4:s:se | E4+G4:h.:ts E4+G4:e:te F4+Ab4:e:ts | F4+Ab4:h:te r:q F3+B3:s:ss G3+C4:s A3+D4:s C4+F4:s:se')
for p,x,y,z,u,v in [('bt','F2','Bb2','C3','D3','Eb3'),('tu','F1','Bb1','C2','D2','Eb2')]:
    bars(p,117,f'{x}:e r:e {x}:e r:e r:e {x}:e r:e {y}:e | r:q {y}:e r:e r:e {y}:e r:q | {z}:e r:e {z}:e r:e r:e {z}:e {u}:e {v}:e | r:q {v}:e r:e {x}:e r:e {x}:e r:e')
for p in ('tr1','tr23','tb'):
    dynamics(p,119,'sfp')
    dynamics(p,119,'f',12)
    dynamics(p,119,'sfp',14)
    dynamics(p,120,'f',12)
# PDF 171 m121–126; m125–126 brass rests.
for p,a,b in [('tr1','A5','G5'),('tr23','C#5+E5','C5+E5'),('tb','D4+G4','D4+F4')]:
    put(p,121,' '.join([a+':e']*7+[b+':e:ts']))
    put(p,122,' '.join([b+':e:te']+[b+':e']*4+[b+':s',b+':s','r:s',b+':e','r:s']))
for p,x,y in [('bt','F2','Bb2'),('tu','F1','Bb1')]:
    bars(p,121,f'{x}:e r:e {x}:e r:e r:e {x}:e r:e {y}:e | r:q {y}:e r:e r:e {y}:e r:q')
for p in ('hn12','hn34'):
    put(p,123,'r:q G4:q G5:h')
    words(p,123,'a2; gliss.',4)
    dynamics(p,123,'f',4)
for p, a,b in [('tb','C4','C3'),('bt','C3','C2'),('tu','C3','C2')]:
    bars(p,123,a+':e r:e '+b+':h.:ts | '+b+':w:te')
words('tb',123,'a2')
# PDF 173 m133–136. Trombone independent parts.
for p in ('hn12','hn34'):
    bars(p,133,'D5:e D5:e C5:e C5:e B4:e. Bb4:s r:e A4:e | r:e D4:e F4:e D4:e Ab4:e G4:s F4:s r:s D4:s C4:e | r:w | r:q D4:q D5:h')
    dynamics(p,133,'f')
    dynamics(p,136,'f',4)
    words(p,136,'gliss.',4)
bars('tr1',133,'A5:e A5:e G5:e G5:e F#5:e. F5:s r:e E5:e | r:e A4:e C5:e A4:e Eb5:e D5:s C5:s r:s A4:s G4:e | r:w | r:e A5:e G5:s Eb5:s D5:e C5:e A4:s C5:s r:s D5:e.')
bars('tr23',133,'A4:e A4:e G4:e G4:e F#4:e. F4:s r:e E4:e | r:e A4:e C5:e A4:e Eb5:e D5:s C5:s r:s A4:s G4:e | r:w | r:e A4:e G4:s Eb4:s D4:e C4:e A3:s C4:s r:s D4:e.')
for p in ('tr1','tr23','tb','bt','tu'): dynamics(p,133,'f')
bars('tb',133,'G3:e G3:e F3:e F3:e C3+E3:e. Db3+Eb3:s r:e D3:e | r:e G3:e Bb3:e G3:e Db4:e C4:s Bb3:s r:s G3:s F3:e | G2:e r:e B2:e r:e C3:e. Db3:s r:e D3:e | r:e G4:e F4:s Eb4:s D4:e Bb3:e G3:s Bb3:s r:s D4:e.')
putv('tb',133,2,'G2:e r:e B2:e r:e r:h')
putv('tb',134,2,'r:e G2:e E2:e r:e E2:e. F2:s r:e F#2:e')
putv('tb',136,2,'r:e A3:e F3:e r:e G3:e. F3:s r:e D3:e')
bars('bt',133,'G2:e r:e B2:e r:e C2:e. Db2:s r:e D2:e | r:e G2:e E2:e r:e E2:e. F2:s r:e F#2:e | G2:e r:e B2:e r:e C2:e. Db2:s r:e D2:e | r:e G2:e E2:e r:e F2:e. E2:s r:e D2:e')
bars('tu',133,'G1:e r:e B1:e r:e C2:e. Db2:s r:e D2:e | r:e G2:e E2:e r:e E2:e. F2:s r:e F#2:e | G1:e r:e B1:e r:e C2:e. Db2:s r:e D2:e | r:e G2:e E2:e r:e F2:e. E2:s r:e D2:e')
# PDF 174. m137 brass full rests.
for p in ('hn12','hn34'):
    put(p,140,'r:q A4:q A5:h')
    dynamics(p,140,'f',4)
    words(p,140,('1.' if p=='hn12' else '3.')+'; gliss.',4)
bars('tr1',138,'r:h r:q C4:s:ss D4:s E4:s G4:s:se | A4:h.:ts A4:e:te C5:e:ts | C5:w:te | D5:h.:ts D5:e:te F5:e:ts')
bars('tr23',138,'r:h r:q G3+C4:s:ss A3+D4:s C4+E4:s D4+G4:s:se | D4+G4:h.:ts D4+G4:e:te F4+B4:e:ts | F4+B4:w:te | A4+D5:h.:ts A4+D5:e:te C5+F5:e:ts')
bars('tb',138,'r:h r:q Bb2+D3:s:ss C3+E3:s D3+G3:s F3+A3:s:se | G3+B3:h.:ts G3+B3:e:te Bb3+D4:e:ts | Bb3+D4:w:te | C4+E4:h.:ts C4+E4:e:te Eb4+G4:e:ts')
for p in ('bt','tu'):
    bars(p,139,'G2:h. G2:e F2:e:ts | F2:h.:te:ts F2:e:te F2:e | E2:h. E2:e Eb2:e:ts')
for p in ('tr1','tr23','tb','bt','tu'):
    dynamics(p,139,'sfp')
    dynamics(p,139,'f',12)
    dynamics(p,139,'sfp',14)
# PDF 175 m142–146, reprise of 117–120.
for p,ch in [('tr1','F5'),('tr23','C5+F5'),('tb','Eb4+G4'),('bt','Eb2'),('tu','Eb2')]:
    put(p,142,ch+':h.:te r:q')
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu'):
    for m in range(143,147):
        import copy
        data[p][m][1]=copy.deepcopy(data[p][m-26][1])
for p in ('hn12','hn34'):
    put(p,146,'r:q D4:q D5:h:tr')
    words(p,146,'a2; gliss.',4)
    dynamics(p,146,'f',4)
# PDF 176 repeat of 113–116; PDF 177 m151–155.
import copy
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu'):
    for m in range(147,151):
        data[p][m][1]=copy.deepcopy(data[p][m-34][1])
for p in ('tr1','tr23','tb','bt','tu'): dynamics(p,147,'f')
for p in ('hn12','hn34'):
    for m in (151,152,153,155):
        data[p][m][1]=copy.deepcopy(data[p][m-55][1])
    put(p,153,join(tri('r:e r:e G4+C5:s G4+C5:s'),tri('G4+C5:e E4+G4:e G4+C5:e'),tri('C5+E5:e C5+E5:s C5+E5:s C5+E5:e'),tri('C5+E5:e A4+C5:e C5+E5:e')))
put('hn12',154,'D5+G5:h B4:h')
put('hn34',154,'Bb4+D5:h G4:h')
for p,s in [('tr1','D#6:w:ts | D#6:w:te | G5:w | F#5:h D5:h | A5:w:ts'),
 ('tr23','F5+B5:w:ts | F5+B5:w:te | C5+F5:w | A4+D5:h F4+A4:h | C5+D#5:w:ts'),
 ('tb','D4+G4:w:ts | D4+G4:w:te | D4+F4:w | C4+E4:h G3+C4:h | D4+G4:w:ts'),
 ('bt','G2:w:ts | G2:w:te | A3:w | G3:h E3:h | G2:w:ts'),
 ('tu','G1:w:ts | G1:w:te | G1:w | G1:h G1:h | G1:w:ts')]:
    bars(p,151,s)
    dynamics(p,151,'f')
# PDF 178–179 m156–163.
for p in ('hn12','hn34'):
    for m in (156,157,158):
        data[p][m][1]=copy.deepcopy(data[p][m-4][1])
    for m in (160,162):
        data[p][m][1]=copy.deepcopy(data[p][m-55][1])
for p,s in [('tr1','A5:w:te | G5:w | F#5:h D5:h | r:h F5:h | C5:h F5:h | D5:w | G5:w | C#5:w:ts'),
 ('tr23','C5+D#5:w:te | B4+E5:w | A4+D5:h F#4+A4:h | r:h A4+C5:h | F4+A4:h A4+C5:h | G4+B4:w | B4+D5:w | F#4+B4:w:ts'),
 ('tb','D4+G4:w:te | D4+F4:w | C4+E4:h G3+C4:h | r:h Bb3+Eb4:h | G3+Bb3:h Bb3+D4:h | A3+C4:w | C4+F4:w | C#3+A3:w:ts'),
 ('bt','G2:w:te | A3:w | G3:h E3:h | r:h G2:h | F2:h F2:h | G2:w | G2:w | C#2:w:ts'),
 ('tu','G1:w:te | G1:w | G1:h G1:h | r:h G1:h | G1:h G1:h | G1:w | G1:w | C#2:w:ts')]:
    bars(p,156,s)
    dynamics(p,163,'fmp')
# PDF 179–182: corrected cross-page chord spellings from staff-line alignment.
for p,ch in [('tr1','C#5'),('tr23','E4+A4'),('tb','C3+G3'),('bt','C2'),('tu','C2')]:
    put(p,163,ch+':w:ts')
    bars(p,164,ch+':w:te:ts | '+ch+':w:te:ts | '+ch+':w:te')
put('tu',166,'A1+C2:w')
data['tu'][166][1][0]['tie_stop_pitches']={'C2'}
# m167–178: entire brass section verified tacet in source.
# PDF 183–184 m179–189.
bars('hn34',179,'C#5:w | B4:w | C#5:w | B4:w')
dynamics('hn34',179,'f')
words('hn34',179,'a2')
bars('hn12',183,'E5:w | D5:w | D5:w | C#5:w')
dynamics('hn12',183,'f')
words('hn12',183,'a2')
for p in ('bt','tu'):
    bars(p,179,'C2:w:ts | C2:w:te | D2:w:ts | D2:w:te | E2:w:ts | E2:w:te | F#2:w:ts | F#2:w:te | D2:w:ts | D2:w:te | E2:w:ts')
    dynamics(p,179,'f')
    dynamics(p,187,'f')
for p in ('hn12','hn34'):
    bars(p,187,'r:h B4+D5:h | A4+C#5:h G4+B4:h | E4+A4:w')
    dynamics(p,187,'f',8)
    words(p,187,'marc.',8)
bars('tr23',187,'F#4:w:ts | F#4:w:te | G#4:w:ts')
dynamics('tr23',187,'f')
words('tr23',187,'2.')
bars('tb',187,'G3+C4:w:ts | G3+C4:w:te | A3+D4:w:ts')
dynamics('tb',187,'f')
# PDF 185 m190–194.
for p in ('hn12','hn34'):
    bars(p,190,'C#5+E5:w | r:h B3+B4:h | D4+D5:h F#4+F#5:h | G4+G5:w | F#4+F#5:w')
bars('tr1',193,'B5:w:ts | B5:w:te')
bars('tr23',190,'G#4:w:te | A4:w:ts | A4+C#5:w | B4+F#5:w:ts | B4+F#5:w:te')
data['tr23'][192][1][0]['tie_stop_pitches']={'A4'}
bars('tb',190,'A3+D4:w:te | B3+E4:w:ts | B3+E4:w:te | D4+F#4:w:ts | D4+F#4:w:te')
bars('bt',190,'E2:w:te | E2:w:ts | E2:w:te | G2:w:ts | G2:w:te')
bars('tu',190,'E2:w:te | E2:w:ts | E2:w:te | F#1:w:ts | F#1:w:te')
for p in ('hn12','hn34','tr1','tr23','tb','bt','tu'):
    dynamics(p,193,'sfp')
    wedge(p,193,'crescendo',1)
    wedge(p,194,'stop',15)
    dynamics(p,194,'ff',15)
# PDF 186 m195–207 complete tacet. PDFs 187–188 m208–217.
for p in ('hn12','hn34'):
    bars(p,208,'r:h D4+A4:h:ss | A4+D5:w:se | r:h E4+A4:h:ss | A4+E5:w:se | r:h F#4+B4:h:ss | C#5+E5:h D5+F#5:h:se | C#5+E5:w:ss | A4+E5:w:se')
    dynamics(p,208,'f',8)
for p,x,y,z,w in [('bt','F#2','G2','B2','F#2'),('tu','F#1','G1','B1','G1')]:
    bars(p,208,f'D2:w:ts | D2:w:te | E2:w:ts | E2:h:te:ts E2:e:te {x}:e {y}:e {z}:e | C2:w:ts | C2:w:te | {w}:w:ts | {w}:w:te | D2:w:ts | D2:w:te')
    dynamics(p,208,'f')
    dynamics(p,216,'f')
for p,ch in [('tr1','G#4'),('tr23','B3+E4'),('tb','E3+A3')]:
    bars(p,216,ch+':w:ts | '+ch+':w:te')
    dynamics(p,216,'f')
# PDFs 189–190 m218–227.
for p,a,b,c,d,e in [('tr1','A4','F#4','C#5','B4','C#5'),('tr23','E4+G#4','C#4+E4','F#4+G#4','E4+G#4','F#4+G#4'),('tb','E3+B3','C3+G3','G3+D4','C3+G3','E3+D4'),('bt','E2','C2','G2','D2','E2'),('tu','E2','C2','G1','D2','E2')]:
    bars(p,218,' | '.join(x+':w:'+tie for x in (a,b,c,d,e) for tie in ('ts','te')))
for m in (219,227): put('tu',m,'E2:h:te:ts E2:e:te F#1:e G1:e B1:e')
for p in ('hn12','hn34'):
    put(p,224,'r:h C#4+C#5:h')
    put(p,225,tri('C#4+C#5:h D4+D5:h E4+E5:h'))
    bars(p,226,'F#4+F#5:w | D4+D5:w')
    dynamics(p,224,'f',8)
    words(p,224,'marc.',8)
# PDFs 191–194 m228–247.
for p in ('hn12','hn34'):
    bars(p,228,'G4+A5:w | D4+D5:h E4+E5:h | F#4+F#5:w | r:q D4:q D5:h:tr')
    words(p,231,'a2; gliss.',4)
    dynamics(p,231,'f',4)
    bars(p,240,'r:h G4+B4:h:ss | A4+C#5:h B4+D5:h | C#5+E5:w:se | A4+D5:h:ss D5+F#5:h | D5+F#5:w:se | C#5+E5:w:ts | C#5+E5:w:te | B4+D5:w')
    dynamics(p,240,'mf',8)
for p,a,b,c,d,e,f,g in [('tr1','E5','G#5','E5','D5','C#5','C#5','F#5'),('tr23','F#4+A4','A4+B4','E5','D5','C#5','G#4+A4','F#4+C#5'),('tb','G3+B3','G3+D4','D4','C4','B3','B3+D4','D3+A3')]:
    bars(p,228,f'{a}:w:ts | {a}:w:te | {b}:w:ts | {b}:w:te | r:h {c}:h | {d}:h {e}:q. {f}:e:ts | {f}:w:te:ts | '+(f'{f}:w:te' if p=='tb' else f'{f}:h:te r:h')+f' | {g}:w:ts | {g}:w:te')
    dynamics(p,232,'f',8)
    words(p,232,'marc.',8)
for p,a,b,c in [('bt','C3','G2','G2'),('tu','C2','G1','G1')]:
    bars(p,228,f'{a}:w:ts | {a}:w:te | {b}:w:ts | {b}:w:te | D2:w:ts | D2:w:te | E2:w:ts | E2:w:te | D2:w:ts | D2:w:te | {c}:w:ts | {c}:w:te')
put('tu',235,'E2:h:te:ts E2:e:te F#1:e G1:e B1:e')
for p,ch in [('tr1','C#5'),('tr23','F#4+G#4'),('tb','G3+C4')]:
    bars(p,238,ch+':w:ts | '+ch+':w:te')
# PDFs 195–198 m248–272.
for p in ('hn12','hn34'):
    put(p,248,'r:h C#4+C#5:h')
    put(p,249,tri('C#4+C#5:h D4+D5:h E4+E5:h'))
    bars(p,250,'F#4+F#5:w | D4+D5:w | A4+A5:w | D4+D5:h E4+E5:h | F#4+F#5:w | r:q D4:q D5:h:tr')
    dynamics(p,248,'f',8)
    words(p,248,'marc.',8)
    dynamics(p,255,'f',4)
    words(p,255,'a2; gliss.',4)
    bars(p,260,'B4+F#5:w:ts | B4+F#5:h:te r:h')
    dynamics(p,260,'f')
    wedge(p,260,'diminuendo',1)
    wedge(p,261,'stop',8)
    dynamics(p,261,'p',8)
for p,a,b,c,d,e in [('tr1','E5','E5','G#5','A5','C#5'),
 ('tr23','G#4+A4','A4+B4','A4+C#5','A4+E5','F#4+G#4'),
 ('tb','G3+D4','A3+E4','G3+C4','B3+E4','G3+D4'),
 ('bt','D2','E2','C2','G2','C3'),
 ('tu','D2','E2','C2','G1','D2')]:
    bars(p,248,' | '.join(x+':w:'+tie for x in (a,b,c,d) for tie in ('ts','te')))
    bars(p,256,' | '.join(e+':w:'+tie for tie in ('ts','te:ts','te:ts','te')))
    dynamics(p,248,'f')
    dynamics(p,256,'fmp')
for p,ch,n in [('hn12','C#5+E5',4),('hn34','B4+F#5',4),('tr1','C#5',6),('tr23','F#4+A4',6),('tb','G3+D4',6),('bt','C3',6),('tu','C2',6)]:
    bars(p,264,' | '.join(ch+':w:'+tie for tie in (['ts']+['te:ts']*(n-2)+['te'])))
    dynamics(p,264,'mf')
    wedge(p,264+n-2,'diminuendo',1)
    wedge(p,264+n-1,'stop',15)
# m270–272: all brass rests in source.
