# Verified visually against p154-155, mm33-42. Do not treat later missing bars as rests.
bars('pf',33,'B1+B2:w:te | A1+A2:w | F#1+F#2:w:ts | F#1+F#2:w:te | r:w | r:w | r:w',2)
put('pf',33,'E5+A5+C#6+D6:q D7:s:ss C#7:s A6:s E6:s D6:s C#6:s A5:s E5:s D5:s C#5:s A4:s E4:s:se')
direction('pf',33,'octave-shift','down',4)
direction('pf',33,'octave-shift','stop',8)
bars('pf',34,'E3+A3+C#4+D4:h E4+A4+C#5+D5:h | E3+A#3+D4:h E4+A#4+C#5:h:ts | E4+A#4+C#5:w:te')
for m in [37,38,39]:
    put('pf',m,join(tri('C#5:e:ss D5:e F#5:e'),tri('A5:e F#5:e D5:e:se'),tri('C#5:e:ss D5:e F#5:e'),tri('A5:e F#5:e D5:e:se')))
dynamics('pf',37,'p')
bars('pf',40,'F#3+B3:w:ts | F#3+B3:h:te | r:w')
bars('pf',40,'B0+B1:w:ts | B0+B1:h:te | r:w',2)
for m in [40,41]:
    for staff in [1,2]:
        data['pf'][m][staff][0]['tremolo']=3
dynamics('pf',40,'sfp')
dynamics('pf',41,'f')
# p156 first system omits piano; second system explicitly rests m48-50.
for m in range(43,51):
    for staff in [1,2]: put('pf',m,'r:w',staff)
def pf_strikes(lo,hi):
    return 'r:q '+lo+':e. '+lo+':s r:s '+hi+':e. '+hi+':e. '+hi+':s'
put('pf',51,pf_strikes('F#3+C#4','G3+D4'))
put('pf',52,pf_strikes('C4+F4','C#4+F#4'))
for m in [51,52]:
    put('pf',m,'F#1:e F#2:q F#2:e F#1:e F#2:q F#2:e',2)
dynamics('pf',51,'f')
for m,x,y in [(53,'F#3+C#4','G3+D4'),(54,'C4+F4','C#4+F#4'),(55,'F#4+C#5','G4+D5'),(56,'C5+F5','C#5+F#5'),(57,'F#4+C#5','G4+D5'),(58,'C5+F5','C#5+F#5')]:
    put('pf',m,pf_strikes(x,y))
    put('pf',m,'F#1:e F#2:q F#2:e F#1:e F#2:q F#2:e',2)
bars('pf',59,'A#4+C#5+F#5:h A4+C5+F5:h | G#4+B4+E5:h G4+Bb4+Eb5:h | Db5+F5+Ab5:h C5+E5+G5:h | B4+D#5+F#5:h Bb4+D5+F5:h')
for m in [59,61]:
    put('pf',m,'F1+F2:h F#1+F#2:h',2)
    put('pf',m+1,'G1+G2:h A1+A2:h',2)
for m in range(63,77,2):
    put('pf',m,'A3:e:ss C#4:e E4:e F4:e E4:e C#4:e A3:e C#4:e')
    put('pf',m+1,'E4:e F4:e E4:e C#4:e A3:e C#4:e E4:e F4:e:se')
for m in range(63,71): put('pf',m,'r:w',2)
bars('pf',71,'A2+A3:w | G2+G3:w | F2+F3:w | Eb2+Eb3:w | D2+D3:w | C#2+C#3:w',2)
for m in [77,79]:
    put('pf',m,'A3:e:ss C#4:e E4:e F4:e E4:e C#4:e A3:e C#4:e')
    put('pf',m+1,'E4:e F4:e E4:e C#4:e A3:e C#4:e E4:e F4:e:se')
put('pf',81,'A3:e:ss C#4:e E4:e F4:e E4:e C#4:e:se r:q')
bars('pf',77,'C2+C3:w | Bb1+Bb2:w | A1+A2:h. G1+G2:q:ts | G1+G2:h:te F1+F2:h:ts | F1+F2:w:te',2)
for m in range(82,86):
    for staff in [1,2]: put('pf',m,'r:w',staff)
for m,x,y in [(86,'F#3+C#4','G3+D4'),(87,'C4+F4','C#4+F#4'),(88,'F#3+C#4','G3+D4'),(89,'C4+F4','C#4+F#4'),(90,'F#4+C#5','G4+D5'),(91,'C5+F5','C#5+F#5'),(92,'F#4+C#5','G4+D5'),(93,'C5+F5','C#5+F#5')]:
    put('pf',m,pf_strikes(x,y))
    put('pf',m,'F#1:e F#2:q F#2:e F#1:e F#2:q F#2:e',2)
dynamics('pf',86,'f')
for staff in [1,2]: bars('pf',94,'r:w | r:h',staff)
for m in [40,41]:
    for staff in [1,2]: data['pf'][m][staff][0]['trem']=3
def pf_block_g(m):
    bars('pf',m,'G4+B4+D5+G5:w:acc | D4+G4+B4+D5:h:acc G4+B4+D5+G5:h:acc | F4+A4+C5+F5:w:acc | E4+G4+C5+E5:h:acc C4+E4+G4+C5:h:acc')
    for i in range(m,m+4): put('pf',i,'G1+G2:w:acc',2)
pf_block_g(96)
pf_block_g(100)
dynamics('pf',96,'ff')
bars('pf',104,'r:h Eb4+G4+Bb4+Eb5:h:acc | G4+Bb4+Eb5+G5:h:acc Bb4+Eb5+G5+Bb5:h:acc | r:h F4+A4+C5+F5:h:acc | A4+C5+F5+A5:h:acc C5+F5+A5+C6:h:acc | r:h G6:h')
bars('pf',104,'G1+G2:h:acc Eb3+G3+Bb3:h:acc | G3+Bb3+Eb4:h:acc Bb3+Eb4+G4:h:acc | G1+G2:h:acc F3+A3+C4:h:acc | A3+C4+F4:h:acc C4+F4+A4:h:acc | r:w',2)
words('pf',108,'gliss. ↓',8)
def pf_funk(a,b,ends):
    return 'r:q '+a+':e. '+a+':s r:s '+a+':s r:e '+a+':e '+(b+':e' if not ends else 'r:e')
def pf_low(l,h,last,tin=False,tout=False):
    return l+':e'+(':te' if tin else '')+' '+h+':q '+h+':e '+l+':e '+h+':q '+last+':e'+(':ts' if tout else '')
for m in [109,113,117,121]:
    g='G4+B4+D5+G5'; bb='F4+Bb4+D5+F5'
    put('pf',m,pf_funk(g,bb,False))
    put('pf',m+1,pf_funk(bb,bb,True))
    tied=(m!=113)
    put('pf',m,pf_low('G1','G2','Bb1',tout=tied),2)
    put('pf',m+1,pf_low('Bb1','Bb2','Bb2',tin=tied),2)
    if m!=121:
        c='G4+C5+E5'; eb='G4+Bb4+Eb5'; f='F4+A4+C5+F5'
        put('pf',m+2,pf_funk(c,eb,False))
        put('pf',m+3,'r:q '+eb+':e. '+eb+':s r:s '+f+':s r:e '+f+':e r:e')
        put('pf',m+2,pf_low('C2','C3','Eb2',tout=True),2)
        put('pf',m+3,'Eb2:e:te Eb3:q Eb3:e F2:e F3:q F3:e',2)
for m in range(123,129): put('pf',m,'r:w')
bars('pf',123,'r:q C1+C2:h.:ts | C1+C2:w:te | r:w | r:w | r:w | r:w',2)
bars('pf',129,'G4+B4+D5+G5:w | F4+A4+C5+F5:h F4+A4+C5:h | E4+G4+C5:w | Eb4+G4+Bb4:h F4+A4+C5+F5:h')
for m in range(129,133): put('pf',m,'G1+G2:w',2)
dynamics('pf',129,'f')
bars('pf',133,'G4+G5:e G4+G5:e F4+F5:e F4+F5:e E4+E5:e. Eb4+Eb5:s r:e D4+D5:e | r:e G3+G4:e Bb3+Bb4:e G3+G4:e Db4+Db5:e C4+C5:s:ss Bb4:s:se r:s G4:s:ss F4:e:se | r:e G4+G5:e Bb4+Bb5:e G4+G5:e Db5+Db6:s D6:s F6:s Db6:s r:s C5+C6:s:ss Bb5:e:se | r:e G4+G5:e F4+F5:s:ss Db5:s:se C5:e Bb4:e G4:s:ss Bb4:s:se r:s C5:e.')
def pf_133_lh():
    return 'G1+G2:e r:e B1+B2:e r:e C2+C3:e. Db2+Db3:s r:e D2+D3:e'
put('pf',133,pf_133_lh(),2)
put('pf',134,'r:e G1+G2:e E1+E2:e r:e E1+E2:e. F1+F2:s r:e F#1+F#2:e',2)
put('pf',135,pf_133_lh(),2)
put('pf',136,'r:e G2+G3:e E2+E3:e r:e F2+F3:e. E2+E3:s r:e D2+D3:e',2)
dynamics('pf',133,'f')
for staff in [1,2]: put('pf',137,'r:h',staff)
put('pf',138,'r:h G6:h');put('pf',138,'r:w',2);words('pf',138,'gliss. ↓',8)
def pf_sustain(m,a,b,st):
    put('pf',m,a+':h.:ts '+a+':e:te '+b+':e:ts',st)
    put('pf',m+1,b+':w:te',st)
pf_sustain(139,'G3+D4+G4','G3+D4+G4',1)
pf_sustain(139,'G1+G2','F1+F2',2)
pf_sustain(141,'G3+C4+G4','Bb3+Eb4+G4',1)
pf_sustain(141,'E2+E3','Eb2+Eb3',2)
for dst,src in [(143,109),(144,110),(145,111),(146,112),(147,109),(148,110),(149,111),(150,112)]+[(m,m-55) for m in range(151,163)]:
    for st in [1,2]: put('pf',dst,[e for e in data['pf'][src][st] if 'direction' not in e],st)
for m in [143,144]:
    for e in data['pf'][m][2]:
        if m==143: e.pop('tie_start',None)
        else: e.pop('tie_stop',None)
dynamics('pf',151,'ff')
for m in range(163,195):
    a,b=('B4:q:ss G4:q A4:q:se','B4:q:ss G4:q A4:q:se') if m%2 else ('F#4:q:ss G4:q E4:q:se','F#4:q:ss G4:q A4:q:se')
    put('pf',m,join(tri(a),tri(b)))
    if m<179: put('pf',m,'r:w',2)
for k,p in enumerate(['C1+C2','D1+D2','E1+E2','F#1+F#2']*2):
    m=179+2*k
    bars('pf',m,p+':w:ts | '+p+':w:te',2)
dynamics('pf',163,'mp')
for m in range(195,208):
    for st in [1,2]: put('pf',m,'r:w',st)
wedge('pf',39,'crescendo');wedge('pf',39,'stop',16)
wedge('pf',40,'crescendo',1);wedge('pf',41,'stop',8)
pf_final=['F#3+G3+A3+D4','F#3+G3+A3+D4','G3+A3+D4+F#4','G3+A3+D4+F#4','G3+A3+D4+F#4','G3+A3+D4+F#4','A3+D4+F#4+G4','A3+D4+F#4+G4']
pf_low_final=['D1+D2','D1+D2','E1+E2','E1+E2','C1+C2','C1+C2','G1+G2','G1+G2']
for m in range(208,232):
    i=(m-208)%8
    for st,ch in enumerate([pf_final[i],pf_low_final[i]],1):
        put('pf',m,' '.join([ch+':h']*2),st)
for m in [208,216,224]:dynamics('pf',m,'f')
for m in range(232,240):
    i=m-232;t='C6' if i in [4,5] else 'B5'
    a=tri('F#5:e:ss G5:e '+t+':e');b=tri('D6:e '+t+':e G5:e:se')
    put('pf',m,join(a,b,a,b))
    ch=pf_low_final[i];put('pf',m,ch+':h '+ch+':h',2)
dynamics('pf',232,'f')
for i in range(8):
    put('pf',240+i,pf_final[i]+':w')
    put('pf',240+i,pf_low_final[i]+':w',2)
dynamics('pf',240,'f')
for i,ch in enumerate(['A4+D5+F#5+G5']*2+['B4+F#5+G5+A5']*2+['D5+F#5+G5+B5+D6','E5+G5+A5+D6','D5+G5+A5+D6','D5+G5+B5+D6']):
    put('pf',248+i,' '.join([ch+':q']*4))
    put('pf',248+i,' '.join([pf_low_final[i]+':q']*4),2)
dynamics('pf',248,'ff')
for i,ch in enumerate(['A3+D4+F#4+G4']*2+['B3+F#4+G4+A4','B3+E4+G4+A4','D4+F#4+G4+B4+D5','E4+G4+A4+D5','D4+G4+A4+D5','D4+G4+B4+D5']):
    put('pf',256+i,' '.join([ch+':h']*2))
    put('pf',256+i,pf_low_final[i]+':w',2)
dynamics('pf',256,'f')
for m in range(264,273):
    flags=(':te' if m>264 else '')+(':ts' if m<272 else '')
    put('pf',m,'C4+D4+G4+B4:w'+flags)
    put('pf',m,'D1+D2:w'+flags,2)
dynamics('pf',264,'ff')
words('pf',265,'自然と消えゆくまで。')
# Final deep-ledger recheck against p198 and bass slur across p169 mm113/114.
for m in range(264,273):
    put('pf',m,'C1+C2:w'+(':te' if m>264 else '')+(':ts' if m<272 else ''),2)
data['pf'][113][2][-1]['tie_start']=True
data['pf'][114][2][0]['tie_stop']=True
