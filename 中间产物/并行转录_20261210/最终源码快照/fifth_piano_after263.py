# Fifth song only. Both piano staves are at written/concert pitch.
for m,s in {264:'r:q C4+E4+A4:q E4+A4+C5+E5:q',265:'A5+A6:q:acc E5+E6:q:acc C5+C6:q:acc',266:'A4+A5:q:acc G4+G5:q:acc F#4+F#5:q:acc',267:'E4+G4+E5:h.:acc',268:'F#4+A4+F#5:h.',269:'G4+B4+G5:h.',270:'A4+C#5+D5+A5:h.',271:'B4+D5+B5:h.'}.items():put('pf',m,s)
for m,s in {264:'G1+G2:h.',265:'F#1+F#2:q:acc G1+G2:q:acc A1+A2:q:acc',266:'B1+B2:q:acc C#2+C#3:q:acc D#2+D#3:q:acc',267:'E2+E3:q:acc E1+E2:q E2:q:ts',268:'E2:q:te E1:q E2:q',269:'E1+E2:h E1+E2:q:ts',270:'E1+E2:q:te E2:q E1:q',271:'E1+E2:h E1+E2:q:ts'}.items():put('pf',m,s,2)
data['pf'][264][2][0]['arpeggiate']=True
wedge('pf',265,'crescendo');wedge('pf',266,'stop',12)
words('pf',267,'più f')
put('pf',272,'D#5+A5+D#6:h.')
put('pf',272,'E1+E2:q:te E2:q E1:q',2)
for m in [273,274]: put('pf',m,'E5+F#5+B5+E6:h.:'+('ts' if m==273 else 'te'))
for m in [273,274]:put('pf',m,'r:h.',2)
for m in range(275,283):
    if m<279: s='E5:e:ss F#5:e G5:e D6:e G5:e:se'
    elif m<281: s='D5:e:ss E5:e F#5:e C6:e F#5:e:se'
    else:s='D5:e:ss E5:e F#5:e B5:e F#5:e:se'
    put('pf',m,'r:e '+s)
    lower,upper=[('E4','B4'),('C4','B4'),('D4','A4'),('G3','G4')][(m-275)//2]
    put('pf',m,upper+':h.',2)
    putv('pf',m,6,lower+':h.:'+('ts' if m%2 else 'te'),2)
data['pf'][274][2].append({'clef':'G2','dur':0})
dynamics('pf',275,'mf')
for m in range(283,287):
    for st in [1,2]:put('pf',m,'r:h.',st)
data['pf'][285][2].append({'clef':'F4','dur':0})
for m,s in {287:'G3+Bb3+Eb4+G4:h G4+Bb4+D5+G5:q',288:'D4+G4+Bb4+D5:q D4+G4+Bb4:q D4+G4:q',289:'G3+Bb3+Eb4+G4:h G4+Bb4+D5+G5:q',290:'G4+Bb4+Eb5:q G4+Bb4:q G4+Bb4+D5+G5:q',291:'F4+A4+C5+F5:q C5+C6:q A4+A5:q',292:'F5:q C5:q F5:q',293:'Eb4+A4+C5+Eb5:h.',294:'F4:h.:se'}.items():put('pf',m,s)
putv('pf',292,3,'F4+A4:h F4+A4:q')
putv('pf',293,3,'r:q F6:s:ss C6:s A5:s G5:s F5:s C5:s A4:s G4:s')
putv('pf',294,3,'r:q D4+A4+C5+D5:q:ss A4:q:se')
for j,p in enumerate(['G1+G2','Eb1+Eb2','F1+F2','D1+D2']):
    m=287+2*j
    put('pf',m,p+':h.:'+('ts' if m<293 else 'ten'),2)
    put('pf',m+1,p+':h.:'+('te' if m<293 else 'ten'),2)
dynamics('pf',287,'f')
for m,p in enumerate(['C4+Eb4+G4+C5','Eb4+G4+Eb5','C5+Eb5+C6','Eb5+F5+Eb6','E4+G4+C5+E5','A4+C5+E5+A5','D5+A5+D6'],295):put('pf',m,p+':h.')
for m,p in enumerate(['C3','Bb2+Bb3','A2+A3','G2+G3','F#2+F#3','E2+E3','D2+D3'],295):put('pf',m,p+':h.',2)
put('pf',302,'A4+A5:e D5+D6:e D5+D6:e E5+E6:e E5+E6:e F#5+F#6:e')
put('pf',302,'C2+C3:q Bb1+Bb2:q A1+A2:q',2)
put('pf',303,'G5+Bb5+D6+G6:h.')
putv('pf',303,3,'r:q G6:s:ss D6:s Bb5:s G5:s D5:s Bb4:s G4:s D4:s')
put('pf',304,'r:q D4+G4+Bb4+D5:q F4+Bb4+D5+F5:q')
putv('pf',304,3,'G3:h.:se')
put('pf',305,'G4+Bb4+D5+G5:h.')
putv('pf',305,3,'r:q Bb3:s:ss D4:s G4:s Bb4:s D5:s G5:s Bb5:s D6:s')
put('pf',306,'G6:q:se F5+Bb5+F6:q C5+C6:q')
put('pf',307,'C5+F5+A5+C6:h.')
putv('pf',307,3,'r:q F4:s:ss A4:s C5:s F5:s A5:s C6:s F6:s A6:s')
direction('pf',307,'octave-shift','down',8)
put('pf',308,'C7:q:se F5+G5+A5+F6:q C5+C6:q')
direction('pf',308,'octave-shift','stop',4)
for m,p in [(309,'E5+F5+Bb5+C6'),(310,'D5+F5+Bb5+D6')]:put('pf',m,p+':h.')
put('pf',311,'G4+C5+Eb5+G5:q. Bb4:q.')
for j,p in enumerate(['G1+G2','Eb1+Eb2','F1+F2']):
    m=303+2*j
    put('pf',m,p+':h.:ts',2)
    put('pf',m+1,p+':h.:te',2)
for m,p in [(309,'Bb1+Bb2'),(310,'Bb1+Bb2'),(311,'C2+C3')]:put('pf',m,p+':h.',2)
dynamics('pf',303,'ff')
put('pf',312,'Bb4+Bb5:q G5:q Bb4+Bb5:q');put('pf',312,'C#2+C#3:h.',2)
put('pf',313,tri('D4+D5:q:acc A4+A5:q:acc D5+D6:q:acc'))
put('pf',313,tri('D2+D3:q:acc A1+A2:q:acc F#1+F#2:q:acc'),2)
put('pf',314,'A5+A6:q:acc r:q r:q');put('pf',314,'D1+D2:q:acc r:q r:q',2)
dynamics('pf',313,'ff')
for m in range(315,321):
    for st in [1,2]:put('pf',m,'r:w' if m in (316,317) else 'r:h.',st)
for m,ch in [(321,'Bb4+D5+G5'),(322,'C5+Eb5+G5'),(323,'Bb4+Eb5+G5')]:
    put('pf',m,trem_pair(ch,'G4','h.')+seq('G4+'+ch+':e:acc G4+'+ch+':e:acc'))
    put('pf',m,trem_pair('G1','G2','h.')+seq('G1+G2:e:acc G1+G2:e:acc'),2)
dynamics('pf',321,'ff');words('pf',321,'pesante')
put('pf',324,trem_pair('D5+F#5+G5','G4','w'));put('pf',324,trem_pair('G1','G2','w'),2)
wedge('pf',324,'diminuendo',9);wedge('pf',324,'stop',16)
for m in [325,326]:
    for st in [1,2]:put('pf',m,'r:w',st)
put('pf',327,trem_pair('Bb5+D6+G6','G5','w'));put('pf',327,trem_pair('G1','G2','w'),2)
put('pf',328,trem_pair('Bb5+D6+G6','G5','h')+seq('G5+Bb5+D6+G6:q:acc r:q'))
put('pf',328,trem_pair('G1','G2','h')+seq('G1+G2:q:acc r:q'),2)
dynamics('pf',327,'fp');wedge('pf',327,'crescendo',1);wedge('pf',328,'stop',8);dynamics('pf',328,'ff',8)
