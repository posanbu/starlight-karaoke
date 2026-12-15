# Fifth, strings, PDF144 m272–286; PDF145 m287–294; PDF146 m295–302. Written pitch.
put('v1',272,'D#5+F#5:e B4:e '*3);put('v2',272,'A4+F#5:e F#4:e '*3);put('va',272,'B3+D#4:q '*3);put('vc',272,'E2:e:st '*6)
for _p,_n in [('v1','E5'),('v2','B4'),('va','F#4')]:
    bars(_p,273,_n+':h.:ts | '+_n+':h.:te')
    words(_p,273,'unis.');wedge(_p,273,'crescendo');wedge(_p,274,'diminuendo');wedge(_p,274,'stop',12)
for _p in ('v1','v2','va','vc','cb'):
    for _m in (283,284,285):put(_p,_m,'r:h.')
for _m in range(272,287):put('cb',_m,'r:h.')
bars('vc',273,'r:h. | r:h. | E2:q:ss B2:q E3:q:ts | E3:q:te F#3:q G3:q:se | C3:q:ss G3:q A3:q:ts | A3:q:te B3:q A3:q:se | A3:q:ss E3:q D3:q:ts | D3:q:te E3:q F#3:q:se | G3:h. | E4+A4:h.')
bars('v2',275,'G4:h:ss F#4:e E4:e:se | F#4:q:ss G4:q B3:q:se | B4:q:ss A4:q. G4:e:se | A4:h. | F#4:q:ss G4:q A4:q:se | C5:h. | C5:h. | B4:h.')
bars('va',275,'G4:h:ss F#4:e E4:e:se | F#4:q:ss G4:q B3:q:se | B4:q:ss A4:q. G4:e:se | A4:h. | E4:q:ss F#4:q G4:q:se | B4:h. | B4:h. | A4:h.')
for _m in range(275,283):
    _n='B5 A5 B5' if _m%2 else 'A5 B5 A5'
    _v=_n.split();put('v1',_m,f'{_v[0]}:q:ss {_v[1]}:q {_v[2]}:q:se')
for _m,_s in {275:'D5:h.:ts',276:'D5:h.:te:ts',277:'D5:h.:te',278:'F#5:h G5:q',279:'D5:h.',280:'E5:h E5:q',281:'D5:h.:ts',282:'D5:h.:te'}.items():putv('v1',_m,2,_s)
for _p in ('v1','v2'):
    put(_p,286,'r:q F#4:s:ss G4:s A4:s Bb4:s C5:s D5:s E5:s F#5:s:se');dynamics(_p,286,'f')
for _p in ('va','vc'):put(_p,286,'r:h.')
for _p in ('v2','va','vc'):dynamics(_p,275,'mf')
for _p in ('v2','va'):words(_p,275,'cantabile')
words('v1',275,'div.');words('v1',286,'unis.');words('vc',282,'div.')
for _p in ('v1','v2'):
    bars(_p,287,'G5:h. | Bb5:q A5:q.:ss Bb5:e:se | D6:h. | Bb5:q A5:q.:ss Bb5:e:se | F5:h C5:q:ts | C5:h C6:q | C6:h:ss Bb5:q:se | A5:q:ss F5:h:se')
    words(_p,287,'espress.')
bars('va',287,'Bb4:q A4:q.:ss Bb4:e:se | D4:h. | Bb3:q A3:q.:ss Bb3:e:se | G4:h. | A4:h. | A4:h. | G4:h. | F4:q:ss C4:q A3:q:se')
bars('vc',287,'G2:q:ss D3:q G3:q:se | D4:h:ss G3:q:se | F2:q:ss Bb2:q E3:q:se | Bb3:h. | G2:q:ss C3:q Bb3:q:se | F4:h. | D4:h:ss D4:q:se | D4:q:ss C4:q A3:q:se')
for _m in range(287,294):put('cb',_m,'r:h.')
put('cb',294,'D3:h.');dynamics('cb',294,'fp');wedge('cb',294,'crescendo');wedge('cb',294,'stop',12)
for _p in ('va','vc'):dynamics(_p,287,'f');words(_p,287,'espress.')
words('vc',287,'unis.')
for _p in ('v1','v2'):put(_p,292,'C5:h:te C6:q')
for _p,_pitches in [('v1',['G4','Bb4','Eb5','G5','Bb5']),('v2',['Eb4','G4','C5','Eb5','G5'])]:
    _a,_b,_c,_d,_e=_pitches
    for _m,(_x,_y,_z) in enumerate([(_a,_b,_c),('C5' if _p=='v1' else 'G4',_c,_d),(_c,_d,_e)],295):
        put(_p,_m,f'r:e {_x}:e {_x}:e {_y}:e {_y}:e {_z}:e')
    _scale='D6 C6 Bb5 A5 G5 F5 Eb5 D5' if _p=='v1' else 'D6 C6 Bb5 A5 G5 F5 Eb5 D5'
    put(_p,298,('Eb6' if _p=='v1' else 'C6')+':q '+ ' '.join(n+':s'+(':ss' if i==0 else ':se' if i==7 else '') for i,n in enumerate(_scale.split())))
bars('v1',299,'r:e C5:s:ss D5:s:se E5:q r:e F#5:s:ss G5:s:se | A5:q r:e A5:s:ss Bb5:s:se C6:q | r:e C6:s:ss D6:s:se E6:q r:e C6:s:ss Bb5:s:se | A5:e D6:e D6:e E6:e E6:e F#6:e')
bars('v2',299,'r:e A4:s:ss B4:s:se C5:q r:e A4:s:ss Bb4:s:se | C5:q r:e C5:s:ss D5:s:se E5:q | r:e C5:s:ss D5:s:se E5:q r:e C5:s:ss Bb4:s:se | A4:e D5:e D5:e E5:e E5:e F#5:e')
bars('va',295,'G3:h.:ts | G3:h:te C4:q | C4:q:ss G3:q C4:q:se | Eb4:h. | D4:h. | D4:h. | F#4:h. | D4:q E4:q F#4:q')
bars('vc',295,'G3:q:ss Eb3:q C3:q:se | Bb2:h. | D4:q:ss G3:q D4:q:se | A3:h. | F#3:h. | E3:h. | D3:h. | C3:q Bb2:q A2:q')
bars('cb',295,'C3:q:acc r:q r:q | r:h. | r:h. | r:h. | F#3:h. | E3:h. | D3:h. | C3:q Bb2:q A2:q')
for _p in ('v1','v2'):words(_p,299,'切れ味！')
for _p in ('v1','v2','va','vc','cb'):
    wedge(_p,302,'crescendo');wedge(_p,302,'stop',12)
dynamics('cb',295,'f');dynamics('cb',299,'f')
