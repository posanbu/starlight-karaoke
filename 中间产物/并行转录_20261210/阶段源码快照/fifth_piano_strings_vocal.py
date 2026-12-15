# PDF140 mm239–246 (3/4). Root verified piano, strings and vocal rows.
for m, s in {
 239:'r:e D5+A5:e G5:q G4+D5:e A4:e', 240:'G4+D5:e A4:q G4+D5:e A4:q',
 241:'r:e E4+A4:e B4:e E5:e A5:e E5:e', 242:'E5+B5:q E5+A5:q B4+E5:q',
 243:'F#4+B4+E5:h F#3:e B3:e', 244:'E4:e F#4:e B4:e E5:e F#5:e B5:e',
 245:'F#5+B5+C#6+F#6:h.:ts',246:'F#5+B5+C#6+F#6:h.:te'}.items():put('pf',m,s)
for m,pitches in ((239,'G1+G2'),(241,'A1+A2'),(243,'B1+B2')):
 put('pf',m,pitches+':h.:ts',2);put('pf',m+1,pitches+':h.:te',2)
for p in ('v1','v2'):
 put(p,239,'r:e G4:e A4:e D5:e A5:q')
 put(p,240,'r:e A4:e D5:e A5:e D6:q')
 put(p,243,join(seq('F#4:h'),tri('B4:e:ss E5:e B4:e:se')))
 put(p,244,join(tri('F#4:e:ss B4:e E5:e:se'),tri('F#5:e:ss B5:e F#5:e:se'),tri('B5:e:ss E6:e A6:e:se')))
put('v1',241,'C#6:q.:ss D6:e:se C#6:e:ss A5:e:se')
put('v1',242,'E5:e:ss B4:e:se A4:q E4:e:ss A4:e:se')
put('v2',241,'r:e A5:e:ss G5:e F#5:e:se E5:e C#5:e')
put('v2',242,'C#5:e:ss E4:e:se E4:q E4:e:ss A4:e:se')
for m,s in {239:'D4:h.:ts',240:'D4:h.:te',241:'E4:h.',242:'C#4:h.',243:'B3:h.',244:'E4:h.'}.items():put('va',m,s)
for m,s in {239:'G2:q:ss D3:q:se A3:q:ts',240:'A3:q:te D3:q:ss G2:q:se',241:'A2:q:ss E3:q:se B3:q:ts',242:'B3:q:te E3:q:ss A2:q:se',243:'B2:q:ss F#3:q:se A3:q:ts',244:'A3:h.:te'}.items():put('vc',m,s)
words('vc',239,'unis.')
for p in ('va','vc'):
 wedge(p,244,'crescendo');wedge(p,244,'stop',12)
put('vo2',246,'r:q r:q B3:q');lyrics('vo2',246,['ま'])
