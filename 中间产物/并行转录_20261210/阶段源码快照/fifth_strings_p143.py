# PDF143 mm264–271, 3/4. Strings.
for p in ('v1','v2'):
 put(p,264,'C6:q:te:se F#6:s:ss E6:s D6:s C6:s B5:s A5:s G5:s F#5:s:se')
 put(p,265,'E5:h F#5:e:ss E5:e:se')
 put(p,266,'D#5:h C#5:s:ss D#5:s E5:s F#5:s:se')
for p,ch in [('v1','E5+G5'),('v2','B4+G5'),('va','B3+E4')]:
 for m in (267,269,271):
  put(p,m,' '.join(f'{ch}:{value}:st' for value in ('e','s','s','e','e','e','e')))
 words(p,267,'div. stacc.')
put('v1',268,'D#5+F#5:e B4:e '*3)
put('v2',268,'A4+F#5:e F#4:e '*3)
put('va',268,'B3+D#4:q '*3)
put('v1',270,'F#5+A5:e C5:e '*3)
put('v2',270,'C5+A5:e A4+C5:e '*3)
put('va',270,'D#4+F#4:q '*3)
put('va',264,'G4:q:te r:e E4:s:ss D4:s:se C4:q')
put('va',265,'r:q A3:q:ten:acc C4:q:ten:acc')
put('va',266,'B3:q:ten:acc C#4:q:ten:acc D#4:q:ten:acc')
put('vc',264,'G4:q:te r:e E4:s:ss D4:s:se C4:q')
put('vc',265,'r:q F#3:q:ten:acc A3:q:ten:acc')
put('vc',266,'F#3:q:ten:acc E3:q:ten:acc D#3:q:ten:acc')
for m in (267,269,271):
 put('vc',m,'E2+B2+G3:q:acc:ten E2:e:st E2:e:st E2:e:st E2:e:st');words('vc',m,'div.');words('vc',m,'unis.',4)
 put('cb',m,'E2+E3:q:acc:ten r:q r:q');words('cb',m,'div.')
for m in (268,270):
 put('vc',m,'E2:e:st '*6)
