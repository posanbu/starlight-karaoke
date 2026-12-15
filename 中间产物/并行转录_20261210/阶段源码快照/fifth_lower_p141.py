# PDF141 / printed140, mm247–254; hand transcribed from enlarged crops.
for m,s in {
247:'E4+B4:q. E4:q.',248:'F#4:q. G4:q.',249:'E4+B4:q. E4:q.',250:'E4+D5:q. E4+C5:q.',
251:'D4+A4:q. D4:q.',252:'A3+F#4:q. A3+E4:q.',253:'D4:q. D4+G4:q.',254:'D4+A4:q. D4+G4:q.'
}.items():put('pf',m,s)
for m,n in [(247,'E2+E3'),(249,'C2+C3'),(251,'A1+A2'),(253,'G1+G2')]:
 put('pf',m,n+':h.:ts',2);put('pf',m+1,n+':h.:te',2)
dynamics('pf',247,'f')
for m,s in {
247:'E4+B4:q:ten E4:e:st E4:e:st E4:e:st E4:e:st',
248:'E4:e:st E4:e:st E4:e:st E4:e:st E4:e:st E4:e:st',
249:'E4+C5:q:ten C5:e:st C5:e:st C5:e:st C5:e:st',
250:'C5:e:st C5:e:st C5:h',
251:'A4+D5:q:ten D5:e:st D5:e:st D5:e:st D5:e:st',
252:'D5:e:st D5:e:st D5:e:st D5:e:st D5:e:st D5:e:st',
253:'G4+D5:q:ten G4:e:st G4:e:st G4:e:st G4:e:st',
254:'G4:e:st G5:e:ten G4:e:st G4:e:st D5:e:ten G4:e:st'
}.items():put('gt',m,s)
dynamics('gt',247,'f')
for m,qn,dot in [(247,'B4','E4'),(248,'F#4','G4'),(249,'B4','E4'),(250,'D5','C5'),
                  (251,'A4','D4'),(252,'F#4','E4'),(253,'D4','G4'),(254,'A4','G4')]:
 for p in ('v1','v2'):put(p,m,f'{qn}:q:ten r:e {dot}:q.')
for m,s in {247:'G3:h.',248:'A3:h:ss G3:q:se',249:'F#3:h:ss E3:q:se',250:'G3:h.',
251:'F#3:h A3:q:ts',252:'A3:q:te F#3:q:ss A3:q:se',253:'C4:h.',254:'A3:h.'}.items():put('va',m,s)
for m,s in {247:'E2:q:ss B2:q G3:q:se',248:'F#3:h:ss E3:q:se',249:'C2:q:ss G2:q C3:q:se',250:'E3:h.',
251:'D2:q:ss A2:q F#3:q:se',252:'E3:q:ss F#3:q A3:q:se',253:'G3:h.',254:'D3:h.'}.items():put('vc',m,s)
for m,s,l in [
(247,'G4:q F#4:q. G4:e',['や','か','し']),
(248,'B3:h D4:q',['の','ほ']),(249,'D4:h E4:q',['ほ','え']),(250,'C4:h C4:q',['み','ぬ']),
(251,'A4:q G4:q. A4:e',['の','き','れ']),(252,'D4:h C4:q',['を','やぶ']),
(253,'C4:h B3:e C4:e',['い','て','や']),(254,'B3:h r:q',['る'])
]:put('vo2',m,s);lyrics('vo2',m,l)
put('vo1',254,'r:q r:q E4:q');lyrics('vo1',254,['み'])
put('ti',247,'E3:q r:q r:q');dynamics('ti',247,'f')
put('cy',247,'u:q:te r:q r:q');dynamics('cy',247,'f')
put('ti',254,'E3:h.');data['ti'][254][1][0]['trill']=True
dynamics('ti',254,'mp');wedge('ti',254,'crescendo');wedge('ti',254,'stop',12)
put('hp',254,seq('G2:e')+[{'forward':True,'dur':10}],2)
words('hp',254,'gliss. ↑',0,2);dynamics('hp',254,'mp',0,2);wedge('hp',254,'crescendo',0,2)
wedge('hp',254,'stop',12,2);dynamics('hp',254,'f',12,2)
