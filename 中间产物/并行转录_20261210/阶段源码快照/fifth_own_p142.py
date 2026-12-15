# PDF142, mm255–263. Piano, strings and vocals only.
for m,s in {255:'E4+C5+E5:h E4+E5:q',256:'E4+B4+E5:h E4+E5:q',257:'E4+A4+E5:h E4+E5:q',
258:'D#4+D#5:q E4+E5:q F#4+F#5:q',259:'F#4+B4+F#5:h G4+B4+G5:q',
260:'F#4+A4+F#5:q D4+A4+D5:h',261:'D4+G4+B4+D5:h.',262:'D5+D6:q C5+C6:q B4+B5:q',
263:'C5+C6:q A6:h'}.items():put('pf',m,s)
putv('pf',261,3,join(seq('r:q'),tri('D5:e G5:e A5:e'),seq('D6:q')))
words('pf',263,'gliss. ↓',4)
for m,s in {255:'A1+A2:h.',256:'G1+G2:h.',257:'F#1+F#2:h.',258:'B1+B2:q C#2+C#3:q D#2+D#3:q',
259:'E2+E3:h.',260:'F#1+F#2:h.',261:'G1+G2:h.',262:'G#1+G#2:h.',263:'A1+A2:h.'}.items():put('pf',m,s,2)
for p in ('v1','v2'):
 for m,s in {255:'E4:q:ss F#4:q G4:q:ts',256:'G4:q:te:se A4:e:ss B4:e C5:e D5:e:se',
 257:'E5:q E6:s:ss D6:s C6:s B5:s A5:s G5:s F#5:s E5:s:se',
 258:'D#5:h B5:q:ts',259:'B5:q:te C6:q:ss B5:q:se',260:'A5:q:ss G5:h:se:ts',
 261:'G5:q:te D6:q:ss D5:q:se',262:'G#5:q:ss F6:q:se E6:q:ts',263:'E6:q:te D6:q:ss C6:q:ts'}.items():put(p,m,s)
for m,s in {255:'C4:q:ss B3:q A3:q:se',256:'C4:q:ss B3:q A3:q:se',257:'C4:q:ss D4:q E4:q:se',
 258:'F#4:q:ss B3:q C4:q:se',259:'B3:h.',260:'D4:h.',261:'D4:h:ss B4:q:ts',
 262:'B4:q:te:se G#4:q:ss B4:q:se',263:'A4:q. E4:s:ss F#4:s:se G4:q:ts'}.items():put('va',m,s)
for m,s in {255:'C4:q:ss B3:q A3:q:se',256:'C4:q:ss B3:q A3:q:se',257:'F#3:h.',
 258:'D#3:h.',259:'E3:h.',260:'F#3:h.',261:'G3:q:ss B3:q D4:q:ts',
 262:'D4:q:te:se F4:h',263:'E4:q. E4:s:ss F#4:s:se G4:q:ts'}.items():put('vc',m,s)
for p in ('va','vc'):words(p,263,'切れ味！',6)
for m,s,l in [(255,'B4:q A4:q. B4:e',['せ','て','み']),(256,'E4:h E4:q',['たい','く']),
 (257,'B4:q A4:q. B4:e',['ろ','に','そ']),(258,'C5:q B4:q F#4:q',['め','ら','れ']),
 (259,'A4:q G4:q r:e F#4:e',['ゆ','く','か']),(260,'F#4:q A4:q B4:q:ts',['ん','じょ','う']),
 (261,'B4:h:te r:q',[''])]:put('vo1',m,s);lyrics('vo1',m,l)
for m,s,l in [(261,'r:q r:q E4:q',['わ']),(262,'D5:q C5:q. B4:e',['た','し','だ']),
 (263,'C5:h r:e A4:e',['け','ずっ'])]:put('vo2',m,s);lyrics('vo2',m,l)
