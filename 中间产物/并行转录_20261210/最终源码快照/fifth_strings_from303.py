# Fifth song: strings, PDF 147–149. Written pitches (also for contrabass).
for p,o in [('v1',6),('v2',5)]:
 a,b,c,d,e,f,g=[n+str(o) for n in ['G','Bb','A','D','F','C','F']]
 hi='C'+str(o+1);lo='Bb'+str(o-1)
 for m,s in {303:a+':h.',304:f'{b}:q {c}:q. {b}:e',305:d+':h.',306:f'{b}:q {c}:q. {b}:e',307:e+':h.',308:hi+':h.:ts',309:f'{hi}:h:te {b}:q',310:b+':h.',311:f'{a}:h {lo}:q:ts',312:f'{lo}:q:te G{o-1}:q G{o-1}:q'}.items():put(p,m,s)
for p,ss in {
 'va':['D4:h.','Bb4:q A4:q. Bb4:e','D4:h.','Bb4:q A4:q. Bb4:e','G4:h G4:q:ts','G4:q:te F4:q:ss Eb4:q:se','Eb4:h.','F4:h.','Eb4:h Bb4:q:ts','Bb4:q:te G4:q G4:q'],
 'vc':['G2:q D3:q Bb3:q','D4:h.','Eb2:q Bb2:q G3:q','D4:h.','C4:h D4:q','C4:h.','C4:h.','C4:h.','Bb3:h G3:q:ts','G3:q:te Bb3:q G3:q'],
 'cb':['G2:h.:ts','G2:h.:te','Eb3:h.:ts','Eb3:h.:te','F2:h.:ts','F2:h.:te','Bb2:h.:ts','Bb2:h.:te','C3:h.','C#3:h.']
}.items():
 for m,s in enumerate(ss,303):put(p,m,s)
for p in ['v1','v2','va','vc','cb']:dynamics(p,303,'ff')
for p,ns,n in [('v1','D5 A5 D6','A6'),('v2','D4 A4 D5','A5'),('va','D4 A4 D5','A5'),('vc','D3+A3 A2+F#3 F#2+D3','D2+G3')]:
 put(p,313,tri(' '.join(i+':q:acc' for i in ns.split())));put(p,314,n+':q:acc:ten r:q r:q')
 if p!='vc':dynamics(p,313,'ff')
words('vc',313,'div.');dynamics('vc',313,'ff')
put('cb',314,'D3:q:acc:ten r:q r:q');dynamics('cb',314,'ff')
put('v2',318,'r:q r:e G5:q.:ts');dynamics('v2',318,'p',6);wedge('v2',318,'crescendo',6)
for p,n in [('v1','F6'),('v2','G5'),('va','D5')]:
 put(p,319,('r:q '+n+':h:ts') if p=='v1' else n+(':h.:te:ts' if p=='v2' else ':h.:ts'));put(p,320,n+':h.:te')
 if p!='v2':dynamics(p,319,'mp',4 if p=='v1' else 0);wedge(p,319,'crescendo',4 if p=='v1' else 0)
 wedge(p,321,'stop')
# Unmeasured single-note tremolo indicated by three strokes on the score.
def _fifth_str_trem(p,m):
 for ev in data[p][m][1][:1]:ev['trem']=3
for p,n in [('v1','G6'),('v2','G5')]:
 for m in range(321,325):
  put(p,m,n+(':w:ts' if m in (321,323) else ':w:te'));_fifth_str_trem(p,m)
for p,ns in [('va',['D3+Bb3','Eb3+C4','G3+Eb4']),('vc',['G2','G2','G2']),('cb',['G2','G2','G2'])]:
 for m,n in enumerate(ns,321):
  put(p,m,f'{n}:h. {n}:e:acc {n}:e:acc');_fifth_str_trem(p,m)
 put(p,324,('A3+F#4' if p=='va' else 'G2')+':w');_fifth_str_trem(p,324)
words('va',321,'div.');words('vc',321,'unis.');words('vc',325,'div.')
for p,a,b,c,d in [('v1','G5','G5','G6','G6'),('v2','G4','G4','G5','G5'),('va','G3+D4','C4+D4','D4+Bb4','Bb3+G4'),('vc','G2+D3','G2+D3','D3+Bb3','G2+D3'),('cb','G2','G2','G2','G2')]:
 dynamics(p,321,'ff');words(p,321,'pesante');put(p,325,a+':w');put(p,326,b+':w');put(p,327,c+':w:ts');put(p,328,c+':h:te '+d+':q:ten r:q');dynamics(p,325,'f');wedge(p,326,'diminuendo',8);wedge(p,327,'stop');dynamics(p,327,'mf');wedge(p,327,'crescendo');wedge(p,328,'stop',8);dynamics(p,328,'ff',8)
# Explicitly reviewed rests on PDF148.
put('cb',313,'r:h')
for p in ('v1','v2','va','vc','cb'):
 for m in (315,316,317,318,319,320):
  if not any('pitch' in ev for ev in data[p][m][1]):
   put(p,m,'r:w' if m in (316,317) else 'r:h.')
for p in ('v1','v2','va'):wedge(p,321,'stop')
