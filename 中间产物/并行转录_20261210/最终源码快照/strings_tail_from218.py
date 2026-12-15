# SSS strings pp189–198. m217 has no outgoing tie or slur.
def _st218trip(notes,slur=True):
    xs=notes.split()
    return join(*(tri(' '.join(n+':e'+(':ss' if slur and j==0 else ':se' if slur and j==2 else '') for j,n in enumerate(xs[i:i+3]))) for i in range(0,len(xs),3)))
_st218low='F#4 G4 B4 D5 B4 G4'
_st218alt='F#4 G4 C5 D5 C5 G4'
_st218va='A3 B3 D4 F#4 D4 B3'
_st218vaalt='C4 D4 E4 F#4 E4 D4'
for _mm in range(218,224):
    for _p in ('v1','v2'):
        _s=_st218alt if _mm in (220,221) else _st218low
        put(_p,_mm,_st218trip((_s+' ')*2))
    _s=_st218vaalt if _mm in (220,221) else _st218va
    put('va',_mm,_st218trip(_s+' '+_st218va))
def _st218run(s):
    return seq(' '.join(x+':s'+(':ss' if i%4==0 else ':se' if i%4==3 else '') for i,x in enumerate(s.split())))
for _p,_s,_run in [
 ('v1',_st218low,'E4 F#4 G4 A4 B4 C5 D5 E5'),
 ('v2',_st218low,'A3 B3 C4 D4 E4 F#4 G4 A4'),
 ('va',_st218va,'E3 F#3 G3 A3 B3 C4 D4 E4'),
]:put(_p,223,join(_st218trip(_s),_st218run(_run)))
_st218high={'v1':'F#5 G5 B5 D6 B5 G5','v2':'A4 B4 D5 F#5 D5 B4','va':'F#4 G4 B4 D5 B4 G4'}
_st218highalt={'v1':'F#5 G5 C6 D6 C6 G5','v2':'C5 D5 E5 F#5 E5 D5','va':'F#4 G4 C5 D5 C5 G4'}
for _mm in range(224,240):
    for _p in ('v1','v2','va'):
        _lo=_st218high[_p];_alt=_st218highalt[_p]
        if _mm in (228,229,236,237) and _p!='v2':_s=_alt+' '+_alt
        elif _mm in (228,236) and _p=='v2':_s=_alt+' '+_lo
        else:_s=_lo+' '+_lo
        put(_p,_mm,_st218trip(_s))
        if _mm in (224,232):dynamics(_p,_mm,'f')
def _st218rep(p,typ,count=4,rest=False):
    return ' '.join(([f'{p}:{typ}:st',f'r:{typ}'] if rest else [f'{p}:{typ}:st'])*count)
def _st218bass(pattern,m):
    _vc=['D2','D2','E2','E2','C3','C3','G2','G2'][pattern]
    _cb=['D3','D3','E3','E3','C3','C3','G2','G2'][pattern]
    for p,z in [('vc',_vc),('cb',_cb)]:
        if pattern==3:
            aa='E2:e:ss F#2:e:se G2:e:ss B2:e:se' if p=='vc' else 'E3:e:ss F#3:e:se G3:e:ss B2:e:se'
            put(p,m,f'{z}:q:st {z}:q:st '+aa)
        elif pattern==5:
            put(p,m,join(seq(f'{z}:q:st {z}:q:st'),_st218trip('C3 E3 D3 C3 B2 A2')))
        elif pattern==7:
            put(p,m,join(seq(_st218rep(z,'q',3)),_st218trip('G2 F#2 E2' if p=='vc' else 'G3 F#3 E3')))
        else:put(p,m,_st218rep(z,'q'))
for _mm in range(218,238):_st218bass((_mm-216)%8,_mm)
for _p in ('vc','cb'):
    for _mm in (224,232):dynamics(_p,_mm,'f')
    put(_p,238,_st218rep('G2','q'))
    put(_p,239,_st218rep('G2','e',8))
# p191 verified high-register variant placements.
for _mm in (228,229,231,236,237):
    for _p in ('v1','va'):put(_p,_mm,_st218trip((_st218highalt[_p]+' ')*2))
    put('v2',_mm,_st218trip(_st218highalt['v2']+' '+_st218high['v2']))
put('v2',223,join(_st218trip(_st218low),_st218run('G3 A3 B3 C4 D4 E4 F#4 G4')))
# Pages 193–194 continuation (BB, mm240–247).
for _mm in range(240,248):
    for _p in ('v1','v2'):
        _s=_st218alt if _mm in (244,245) else _st218low
        put(_p,_mm,_st218trip((_s+' ')*2))
    _s=_st218vaalt if _mm in (244,245) else _st218va
    put('va',_mm,_st218trip(_s+' '+_st218va))
for _p,_s,_run in [
 ('v1',_st218low,'E4 F#4 G4 A4 B4 C5 D5 E5'),
 ('v2',_st218low,'G3 A3 B3 C4 D4 E4 F#4 G4'),
 ('va',_st218va,'E3 F#3 G3 A3 B3 C4 D4 E4'),
]:
    put(_p,247,join(_st218trip(_s),_st218run(_run)))
    dynamics(_p,240,'mf');wedge(_p,247,'crescendo',8);wedge(_p,247,'stop',16)
bars('vc',240,'D2+D3:w:ts | D2+D3:w:te | E2+E3:w:ts | E2+E3:h:te:ts E2+E3:e:te F#2+F#3:e:ss G2+G3:e B2+B3:e:se | C3+C4:w:ts | C3+C4:w:te | G2+G3:w:ts | G2+G3:h.:te A2+A3:s:ss G2+G3:s F#2+F#3:s E2+E3:s:se')
bars('cb',240,'D3:w:ts | D3:w:te | E3:w:ts | E3:h:te:ts E3:e:te F#3:e:ss G3:e B2:e:se | C3:w:ts | C3:w:te | G2:w:ts | G2:h.:te A3:s:ss G3:s F#3:s E3:s:se')
words('vc',240,'div.')
for _p in ('vc','cb'):
    dynamics(_p,240,'f')
    wedge(_p,247,'crescendo',12);wedge(_p,247,'stop',16)
# Pages 195–196 mm248–255 détaché (no slur).
for _mm in range(248,256):
    for _p in ('v1','v2','va'):
        _lo=_st218high[_p];_alt=_st218highalt[_p]
        _s=(_alt+' '+_lo if _p=='v2' else _alt+' '+_alt) if _mm in (252,253) else _lo+' '+_lo
        put(_p,_mm,_st218trip(_s,False))
        if _mm==248:
            dynamics(_p,_mm,'ff');words(_p,_mm,'détaché')
for _p,_scale,_pitch in [('vc',('D2','E2','C3','G2'),'D2+D3'),('cb',('D4','E4','C4','G3'),'D4')]:
    for _mm in range(248,256):
        _z=_scale[(_mm-248)//2]
        put(_p,_mm,_st218rep(_z,'e',4,True))
    _aa='E2:e F#2:e G2:e B2:e' if _p=='vc' else 'E4:e F#4:e G4:e B3:e:st'
    put(_p,251,_st218rep(_scale[1],'e',2,True)+' '+_aa)
    put(_p,253,join(seq(_st218rep(_scale[2],'e',2,True)),_st218trip('C3 E3 D3 C3 B2 A2',False)))
    for _ev in data[_p][253][1]:
        if _ev.get('pitch') not in (None,'r'):
            _ev['art']='staccato';_ev['articulations']=['staccato']
    put(_p,255,_st218rep(_scale[3],'e',8))
    dynamics(_p,248,'ff')
put('vc',248,'D2+D3:e:st r:e '+_st218rep('D2','e',3,True))
words('vc',248,'unis.',4)
# Pages 196–197 mm256–263.
for _mm in range(256,264):
    for _p in ('v1','v2','va'):
        _lo=_st218high[_p];_alt=_st218highalt[_p]
        _s=(_alt+' '+_lo if _p=='v2' else _alt+' '+_alt) if _mm in (260,261) else _lo+' '+_lo
        put(_p,_mm,_st218trip(_s))
        if _mm==256:dynamics(_p,_mm,'f')
for _p,_pp in [('vc','D2'),('cb','D3')]:
    bars(_p,256,f'{_pp}:w:ts | {_pp}:w:te:ts | {_pp}:w:te:ts | {_pp}:w:te')
    dynamics(_p,256,'f')
# Page 198 Finale EE all five sustained/tied, fade to the final release.
for _p,_pp in [('v1','G4+B4'),('v2','D4+F#4'),('va','G3'),('vc','C3'),('cb','C3')]:
    bars(_p,264,' | '.join([_pp+':w:ts']+[_pp+':w:te:ts']*7+[_pp+':w:te']))
    dynamics(_p,264,'f')
    if _p in ('v1','v2'):words(_p,264,'div.')
    wedge(_p,268,'diminuendo')
    wedge(_p,272,'stop',16)
