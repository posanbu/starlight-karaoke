# Fifth score, physical PDF 140: m239–246. No unreviewed measures implied.
for p in ('fl1','fl2'):
 put(p,243,join(seq('r:q r:q'),tri('B4:e:ss E5:e B4:e:se')))
 put(p,244,join(tri('F#4:e:ss B4:e E5:e:se'),tri('F#5:e:ss B5:e F#5:e:se'),tri('B5:e:ss E6:e A6:e:se')))
 dynamics(p,243,'f',8)
words('fl2',243,'Picc.')
# fl2 is written pitch: arrange actual instrument switch and +8 playback in score assembly.
for p,n in [('ob1','E5'),('ob2','B4'),('cl1','G#4'),('cl2','F#4')]:
 put(p,244,n+':h.')
for p,n in [('bs1','F#3'),('bs2','B2'),('tr1','F#5'),('tr2','C#5'),('tr3','B4')]:
 put(p,243,n+':h.:ts');put(p,244,n+':h.:te')
for p,n in [('hn12','F#4+C#5'),('hn34','E4+C#5')]:
 for m,ch in [(240,'E4'),(241,'E4+B4'),(242,'E4+G#4'),(244,n)]:put(p,m,ch+':h.')
for p,x,y in [('tb1','E4','F#4'),('tb2','C#4','E4'),('bt','A3','B3')]:
 for m,s in [(239,'r:q r:q G3:q'),(240,'D4:h G3:q'),(241,'C#4:h.'),(242,x+':h.'),(243,y+':h.:ts'),(244,y+':h.:te')]:put(p,m,s)
for p in ('ob1','ob2','cl1','cl2','hn12','hn34'):
 dynamics(p,244,'mp');wedge(p,244,'crescendo');wedge(p,244,'stop',11);dynamics(p,244,'f',11)
for p in ('bs1','bs2','tr1','tr2','tr3','tb1','tb2','bt'):
 dynamics(p,243,'sfzp');wedge(p,243,'crescendo');wedge(p,244,'stop',11);dynamics(p,244,'f',11)
# Fifth score physical PDF 141, mm247–254. Clefs/key as previous page.
for p in ('fl1','fl2'):
 put(p,250,'G5:s:ss A5:s B5:s C6:s B5:s C6:s D6:s E6:s D6:s C6:s B5:s A5:s:se');dynamics(p,250,'f')
 put(p,254,'G4:s:ss A4:s B4:s C5:s D5:s E5:s F#5:s G5:s A5:s B5:s C6:s D6:s:se');dynamics(p,254,'mf');wedge(p,254,'crescendo')
put('ob1',251,'r:q D5:q:ss D6:q:ts');dynamics('ob1',251,'f',4)
put('ob1',252,'D6:h:te C6:q:se')
put('ob1',253,'C6:h:ss B5:e C6:e')
put('ob1',254,'B5:h.:se');wedge('ob1',254,'diminuendo');wedge('ob1',254,'stop',11);dynamics('ob1',254,'mp',11)
for p,n in [('bs1','G3'),('bs2','G2'),('tb1','G3'),('tb2','G3'),('bt','G2')]:
 put(p,254,n+':h.');dynamics(p,254,'mp');wedge(p,254,'crescendo')
# PDF 142, mm255–263, continuing crescendi from p141.
for p in ('fl1','fl2','bs1','bs2','tb1','tb2','bt'):wedge(p,255,'stop')
for p in ('fl1','fl2'):
 put(p,255,'E6:q:acc:st r:q r:q');dynamics(p,255,'f')
 put(p,259,'G5:h.');dynamics(p,259,'f')
 put(p,260,'A5:q G5:s:ss F#5:s E5:s D5:s E5:s F#5:s G5:s A5:s:se')
 put(p,261,'B5:q B5:h:tr');put(p,262,'D6:q:ss C6:q B5:q:se');put(p,263,'C6:q:ten r:q r:q')
for p,fst,begin,hold,mid,last in [('ob1','G5','A5','B5','G#5','A5'),('ob2','C5','D5','G5','F5','E5')]:
 put(p,259,fst+':h.');dynamics(p,259,'f')
 put(p,260,begin+':q G5:s:ss F#5:s E5:s D5:s E5:s F#5:s G5:s A5:s:se')
 put(p,261,'B5:q B5:h:tr' if p=='ob1' else hold+':h.');put(p,262,mid+':h.');put(p,263,'r:q '+last+':h')
for p in ('cl1','cl2','hn12','hn34'):
 horn=p.startswith('hn')
 ss=['G4:q:ss A4:q:se B4:q:ts','B4:q:te C#5:e:ss D5:e E5:e F#5:e:se','E5:h:ss D5:q:se','C#5:q:ss F#4:h:se','C#5:h:ss D5:q:se','C#5:q:ss B4:h:ts','B4:h.:te:se','r:q D#5:q F#5:q','E5:q r:e B4:s:ss C#5:s:se D5:q:ts'] if horn else ['D4:q:ss E4:q F#4:q:ts','F#4:q:te G#4:e A4:e B4:e C#5:e','B4:h A4:q','G#4:q C#4:h:se','G#4:h:ss A4:q','G#4:q E4:q B4:q','E5:h.:se','r:q A#4:q C#5:q','B4:q r:e F#4:s:ss G#4:s:se A4:q:ts']
 for m,s in enumerate(ss,255):put(p,m,s)
 dynamics(p,255,'mf');dynamics(p,262,'f',4);words(p,263,'切れ味！',4)
 if horn:words(p,255,'a2');wedge(p,261,'diminuendo');wedge(p,262,'stop')
for p,ss in [('bs1',['A3:h.','A3:h.','C4:h.','B3:q:ss F#3:h:se','F#3:h:ss G3:q:se','D3:h.','G3:h.','F3:h.']),('tb1',['A3:h.','A3:h.','C4:h.','B3:q F#3:h','E3:h.','A3:h.','B3:h.','B3:h.','r:q E4:h']),('tb2',['E3:h.','E3:h.','E3:h.','D#3:h.','B2:h.','D3:h.','D3:h.','F3:h.','r:q A3:h'])]:
 for m,s in enumerate(ss,255):put(p,m,s)
 dynamics(p,255,'mf')
for p in ('bs2','bt'):
 for m,s in enumerate(['A2:h.','G2:h.','F#2:q G2:q A2:q','B2:q C#3:q D#3:q','E2:h.','F#2:h.','G2:h.','G#2:h.'],255):put(p,m,s)
 dynamics(p,255,'mf')
for p,n in [('tr1','F#5'),('tr2','D5'),('tr3','B4')]:put(p,263,'r:q '+n+':h')
for p in ('ob1','ob2','tr1','tr2','tr3','tb1','tb2'):dynamics(p,263,'sfz',4);dynamics(p,263,'mp',5);wedge(p,263,'crescendo',6)
# PDF 143: mm264–271.
for p in ('fl1','fl2'):
 put(p,264,'r:q F#6:s:ss E6:s D6:s C6:s B5:s A5:s G5:s F#5:s:se');dynamics(p,264,'f',4)
 put(p,265,'E5:q:st r:q r:q')
 put(p,270,'E5:s:ss F#5:s G5:s A5:s G5:s A5:s B5:s C6:s A5:s B5:s C6:s D#6:s:se')
for p,n in [('ob1','A5'),('ob2','E5'),('tr1','F#5'),('tr2','D5'),('tr3','B4'),('tb1','E4'),('tb2','A3')]:
 put(p,264,f'{n}:s:st {n}:s:st {n}:e:st r:q r:q');wedge(p,264,'stop');dynamics(p,264,'f')
for p in ('cl1','cl2','hn12','hn34'):
 put(p,264,'D5:q:te r:e B4:s:ss A4:s:se G4:q' if p.startswith('hn') else 'A4:q:te r:e F#4:s:ss E4:s:se D4:q')
for p,s1,s2 in [('ob1','r:q C5:q:acc E5:q:acc','D#5:q:acc E5:q:acc F#5:q:acc'),('ob2','r:q A4:q:acc C5:q:acc','B4:q:acc C#5:q:acc D#5:q:acc'),('cl1','r:q B3:q:acc D4:q:acc','C#4:q:acc D#4:q:acc E#4:q:acc'),('cl2','r:q B3:q:acc D4:q:acc','C#4:q:acc D#4:q:acc E#4:q:acc'),('hn12','r:q B3+E4:q:ten E4+G4:q:ten','C#4+F#4:q:ten E4+G#4:q:ten E4+A#4:q:ten'),('hn34','r:q B3+E4:q:ten E4+G4:q:ten','C#4+F#4:q:ten E4+G#4:q:ten E4+A#4:q:ten')]:
 put(p,265,s1);put(p,266,s2);wedge(p,265,'crescendo',4);wedge(p,267,'stop')
for p in ('bs1','bs2','tb1','tb2','bt','tu'):
 o=1 if p=='tu' else 2
 put(p,265,f'F#{o}:q:acc G{o}:q:acc A{o}:q:acc');put(p,266,f'B{o}:q:acc C#{o+1}:q:acc D#{o+1}:q:acc')
 if p in ('bs1','bs2','bt','tu'):dynamics(p,265,'f')
 wedge(p,265,'crescendo');wedge(p,267,'stop')
for p,n in [('fl1','E5'),('fl2','E5'),('ob1','G5'),('ob2','B4'),('cl1','F#4'),('cl2','A3'),('bs1','B2'),('bs2','E2'),('hn12','D4+B4'),('hn34','B3+B4'),('tr1','F#5'),('tr2','C#5'),('tr3','A4'),('tb1','G3'),('tb2','E3'),('bt','B2'),('tu','E2')]:
 for m in (267,269,271):
  ss='E6' if m==271 and p.startswith('fl') else n
  put(p,m,ss+':q:acc:ten r:q r:q')
 words(p,267,'più f');dynamics(p,267,'f')
# PDF 144: wind/brass staves omitted mm272–278, and only brass plays in system 2.
for p,last in [('hn12','B4+E5'),('hn34','F#4+E5')]:
 put(p,283,'C#4+F#4:h.');dynamics(p,283,'mf')
 put(p,284,'F#4+B4:q:st '+last+':h:ts');put(p,285,last+':h.:te')
for p,n in [('tr1','G#5'),('tr2','C#5'),('tr3','B4'),('tb1','D4'),('tb2','A3'),('bt','F#3')]:
 put(p,284,'r:q '+n+':h:ts');put(p,285,n+':h.:te')
for p in ('hn12','hn34','tr1','tr2','tr3','tb1','tb2','bt'):
 dynamics(p,284,'fp',4);wedge(p,284,'crescendo',4);wedge(p,285,'stop',11);dynamics(p,285,'f',11)
# PDF 145: mm287–294, concert Bb (two flats).
for p in ('fl1','fl2'):
 put(p,290,'D5:s:ss C5:s Bb4:s A4:s Bb4:s C5:s D5:s Eb5:s F5:s G5:s A5:s Bb5:s:se');dynamics(p,290,'f')
 put(p,291,'C6:h.:tr');put(p,292,'C6:h.')
 put(p,293,'r:q r:q F6:s:ss Eb6:s D6:s C6:s')
 put(p,294,'Bb5:s A5:s Bb5:s C6:s Bb5:s A5:s G5:s F5:s Eb5:s D5:s C5:s Bb4:s:se')
for p in ('hn12','hn34'):
 for m,s in enumerate(['F5:q:ss E5:q. F5:e:se','A4:h.','F4:q:ss E4:q. F4:e:se','D5:h.','r:q r:q F4:q','G4:h Bb4:q','D5:h.','C5:q G4:h'],287):put(p,m,s)
 dynamics(p,287,'f');words(p,287,'a2')
for p,a,b in [('tb1','Bb3','Bb3'),('tb2','G3','G3'),('bt','D3','Eb3')]:
 put(p,287,a+':h.:ts');put(p,288,a+':h.:te');put(p,289,b+':h.');put(p,290,b+':h.')
 put(p,291,'r:q F3:q Bb3:q');put(p,292,'A3:q F3:q C3:q')
 if p!='bt':put(p,293,'r:q Eb3:q C3:q')
 dynamics(p,287,'f')
for p,n in [('bs1','D2'),('bs2','D2'),('tr1','E5'),('tr2','B4'),('tr3','G4'),('tb1','D3'),('tb2','D3'),('bt','D2'),('tu','D2')]:
 put(p,294,n+':h.');dynamics(p,294,'fp');wedge(p,294,'crescendo')
# PDF 146, 295–302.
for p in ('bs1','bs2','tr1','tr2','tr3','tb1','tb2','bt','tu'):wedge(p,295,'stop')
for p in ('fl1','fl2'):
 put(p,295,'C5:q:ten r:q r:q')
 put(p,298,'r:q D6:s:ss C6:s Bb5:s A5:s G5:s F5:s Eb5:s D5:s:se');dynamics(p,298,'f',4)
for p in ('fl1','fl2','ob1','ob2'):
 if p=='ob2':
  ss=['r:e A4:s:ss B4:s:se C5:q r:e A4:s:ss B4:s:se','C5:q r:e C5:s:ss D5:s:se E5:q','r:e C5:s:ss D5:s:se Eb5:q r:q','F#5:q G5:q A5:q']
 else:
  ss=['r:e C5:s:ss D5:s:se E5:q r:e F#5:s:ss G5:s:se','A5:q r:e A5:s:ss Bb5:s:se C6:q','r:e C6:s:ss D6:s:se Eb6:q '+('r:q' if p=='ob1' else 'r:e C6:s:ss Bb5:s:se'),('F#5:q G5:q A5:q' if p=='ob1' else 'A5:e D6:e D6:e E6:e E6:e F#6:e')]
 for m,s in enumerate(ss,299):put(p,m,s)
 words(p,299,'切れ味！');wedge(p,302,'crescendo')
for p,a,b,c in [('ob1','Eb5','Eb5','C5'),('ob2','C5','C5','A4'),('cl1','F5','F5','D5'),('cl2','A4','A4','A4')]:
 put(p,295,a+':h.:ts');put(p,296,a+':h.:te');put(p,297,b+(':h.:ts' if b==c else ':h.:ss'));put(p,298,c+(':h.:te' if b==c else ':h.:se'));dynamics(p,295,'mf')
for p,ss in [('cl1',['G#4:h.','B4:h.','B4:h.','G#4:q A4:q B4:q']),('cl2',['E4:h.:ts','E4:h.:te','E4:h.','D4:q C4:q B3:q'])]:
 for m,s in enumerate(ss,299):put(p,m,s)
 wedge(p,302,'crescendo');dynamics(p,299,'f')
for p in ('bs1','bs2','tb1','tb2','bt'):
 low=p in ('bs1','bs2','bt')
 for m,s in enumerate([('C2' if low else 'C3')+':q:acc Eb3:q C3:q','Bb2:h.','r:q C3:q A2:q','G2:h.'],295):put(p,m,s)
 for m in (296,298):wedge(p,m,'diminuendo',8);wedge(p,m,'stop',11)
 dynamics(p,295,'f')
for p in ('hn12','hn34'):
 for m,s in enumerate(['r:q D4:q F4:q','Bb4:h.','r:q E4:q G4:e:ss Bb4:e:se','D5:h.','r:q G4:q E4:q','C5:h A4:q','E5:h C#5:q','A4+C#5:q G4+D5:q C#5+E5:q'],295):put(p,m,s)
 wedge(p,298,'diminuendo',8);wedge(p,298,'stop',11);dynamics(p,299,'f',4);wedge(p,302,'crescendo')
for p,a,b in [('tr1','F5','D5'),('tr2','D5','A4'),('tr3','A4','F4')]:
 for m in (295,297):put(p,m,f'r:e {a}:s:st {a}:s:st {a}:e:st {b}:s:st {b}:s:st {b}:q:st')
 dynamics(p,295,'f');put(p,299,'B4:h.:ts');put(p,300,'B4:h.:te');dynamics(p,299,'mf')
for p,z,s in [('tr1','E5','E5:q F#5:q G#5:q'),('tr2','B4','B4:q C5:q D5:q'),('tr3','G#4','G#4:q A4:q B4:q')]:
 put(p,301,z+':h.');put(p,302,s);wedge(p,302,'crescendo')
put('tu',295,'C2:q:acc r:q r:q');dynamics('tu',295,'f')
for p,ss in [('bs1',['A3','F#3','F#3','A3:q E3:q F#3:q']),('bs2',['F#2','E2','D2','C3:q Bb2:q A2:q']),('tb1',['F#3','E3','D3','D4:q C4:q D4:q']),('tb2',['F#3','E3','D3','A3:q F#3:q A3:q']),('bt',['F#3','E3','D3','C3:q Bb2:q A2:q']),('tu',['F#2','E2','D2','C2:q Bb1:q A1:q'])]:
 for m,s in enumerate(ss,299):put(p,m,s+':h.' if m<302 else s)
 wedge(p,302,'crescendo');dynamics(p,299,'f')
# PDF147 mm303–311. Key concert Bb.
for p in ('fl1','fl2'):
 put(p,303,'G6:h.');dynamics(p,303,'ff')
 put(p,305,'r:q Bb4:s:ss C5:s D5:s Eb5:s F5:s G5:s A5:s Bb5:s:se')
 put(p,306,'C6:h.:tr');put(p,307,'C6:h.')
 for m,s in [(308,'Eb6:h:ss C6:q:se'),(309,'C6:q:ss D6:q. Eb6:e:se'),(310,'D6:h.')]:put(p,m,s)
def _r147(a,b=None):return f'{a}:q {b or a}:q. {a}:e'
for p,a,b,z,u,k,j,last in [('ob1','G5','Bb5','D5','F5','Eb6:h:ss C6:q:se','C6:q:ss D6:q. Eb6:e:se','D6'),('ob2','G5','Bb5','D5','F5','A5:h.','F5:h.','F5'),('cl1','A4','C5','E4','G4','B4:h.','D5:h.','C5'),('cl2','C4','E4','C4','C4','D4:h.','E4:h.:ts','E4')]:
 mid={'ob1':'A5','ob2':'A5','cl1':'B4','cl2':'E4'}[p]
 for m,s in enumerate([a+':h.',_r147(b,mid),z+':h.',_r147(b,mid),u+':h.',k,j,last+(':h.:te' if p=='cl2' else ':h.')],303):put(p,m,s)
 dynamics(p,303,'ff')
for p,ss in [('bs1',['D3:h.',_r147('Bb3','A3'),'Bb3:h.',_r147('Bb3','A3'),'F3:h.','A3:h.','F3:h.:ts','F3:h.:te','G3:h.']),('bs2',['G2:h.',_r147('G2'),'Eb2:h.',_r147('Eb2'),'F2:h.','F2:h.','Bb2:h.:ts','Bb2:h.:te','C3:h.'])]:
 for m,s in enumerate(ss,303):put(p,m,s)
 dynamics(p,303,'ff')
for p,last in [('hn12','F5+A5'),('hn34','C5+A5')]:
 for m,s in enumerate(['A4+D5:h.',_r147('A4+F5','A4+E5'),'F4+A4:h.',_r147('A4+F5','A4+E5'),'G4+C5:h.','C5+G5:h.'],303):put(p,m,s)
 put(p,309,'G5:h.');putv(p,309,2,'C5:h Bb4:q');put(p,310,last+':h.');put(p,311,'r:q G3:q D4:q')
 dynamics(p,303,'ff')
for p,ss in [('tr1',['A5:h.',_r147('C6','B5'),'E5:h.',_r147('C6','B5'),'G5:h.','G5:h.','D6:h.','C6:h.']),('tr2',['E5:h.',_r147('C6','B5'),'E5:h.',_r147('C6','B5'),'D5:h.','D5:h.','G5:h.','G5:h.']),('tr3',['C5:h.',_r147('E5'),'C5:h.',_r147('E5'),'C5:h.','B4:h.','D5:q E5:q. F5:e','E5:h.']),('tb1',['Bb3:h.',_r147('Bb3','A3'),'Bb3:h.',_r147('Bb3','A3'),'C4:h.','C4:h.','Eb4:h.','D4:h.','r:q C3:q G3:q']),('tb2',['G3:h.','D3:q D3:h','G3:h.','G3:q G3:h','Bb3:h.','A3:h.','F3:h.','F3:h.','r:q C3:q G3:q']),('bt',['G2:h.','G2:q G2:h','Eb3:h.','Eb3:q Eb3:h','r:q F3:q C3:q','F2:h.','Bb2:h.','Bb2:h.','r:q C2:q G2:q'])]:
 for m,s in enumerate(ss,303):put(p,m,s)
 dynamics(p,303,'ff')
put('tu',303,'G1:q:acc:ten r:q r:q');dynamics('tu',303,'ff')
for p in ('ob1','ob2','cl1','cl2','bs1','bs2','hn12','hn34','tr1','tr2','tr3','tb1','tb2','bt','tu','fl1','fl2'):wedge(p,303,'stop')
# PDF148 mm312–321 (2/4 at 313, 3/4 at 314, silent winds during mm315–320).
for p,s in [('bs1','G3:h.'),('bs2','C#3:h.'),('hn12','G#4:q D4:h'),('hn34','G#4:q D4:h'),('tb1','Bb3:q E4:h'),('tb2','Bb3:q G3:h'),('bt','C#3:h.')]:put(p,312,s)
for p,a,b,c,n in [('fl1','D5','A5','D6','A6'),('fl2','D4','A4','D5','A5'),('ob1','D5','A5','D6','C6'),('ob2','D5','A5','D6','G5'),('cl1','E4','B4','E5','E5'),('cl2','E4','B4','E5','A4'),('bs1','D4','A3','F#3','D3'),('bs2','D3','A2','F#2','D2'),('hn12','A3','E4','A4','G4+E5'),('hn34','A3','E4','A4','G4+E5'),('tr1','E4','B4','E5','B5'),('tr2','E4','B4','E5','E5'),('tr3','E4','B4','E5','D5'),('tb1','D4','A3','F#3','D3'),('tb2','D4','A3','F#3','D3'),('bt','D3','A2','F#2','D2'),('tu','D3','A2','F#2','D2')]:
 put(p,313,tri(f'{a}:q:acc {b}:q:acc {c}:q:acc'));put(p,314,n+':q:acc:ten r:q r:q');dynamics(p,313,'ff')
for p,ns in [('fl1','D6 Bb5 D6 Bb5 G5 D5'),('fl2','D6 Bb5 D6 Bb5 G5 D5'),('ob1','D5 Bb4 D5 Bb4 G4 D4'),('ob2','D5 Bb4 D5 Bb4 G4 D4'),('cl1','E5 C5 E5 C5 A4 E4'),('cl2','E5 C5 E5 C5 A4 E4')]:
 a,b,c,d,e,f=ns.split();x=join(tri(f'{a}:e:ss {b}:e {c}:e'),tri(f'{d}:e {e}:e {f}:e:se'));put(p,321,join(x,x));dynamics(p,321,'f');words(p,321,'pesante')
for p,n in [('bs1','D3'),('bs2','G2'),('hn12','F4+D5'),('hn34','F4+D5'),('tr1','A5'),('tr2','C5'),('tr3','A4'),('tb1','G3'),('tb2','D3'),('bt','G2'),('tu','G1')]:
 put(p,321,f'{n}:h. {n}:e:acc {n}:e:acc');dynamics(p,321,'ff');words(p,321,'pesante')
# PDF 149, mm322–328, end. 4/4 throughout.
for p in ('fl1','fl2','ob1','ob2','cl1','cl2'):
 for m in (322,323,324):
  if p.startswith('fl'):ns=('Eb6','C6','A5','Eb5') if m!=324 else ('F#6','D6','A5','D5')
  elif p.startswith('ob'):ns=('Eb5','C5','A4','Eb4') if m!=324 else ('F#5','D5','A4','D4')
  else:ns=('F5','D5','B4','F4') if m!=324 else ('G#5','E5','B4','E4')
  a,b,c,d=ns
  f=('r' if m==322 and p.startswith('cl') else a)
  put(p,m,join(tri(f'{f}:e {b}:e {a}:e'),tri(f'{b}:e {c}:e {d}:e'),tri(f'{a}:e {b}:e {a}:e'),tri(f'{b}:e {c}:e {d}:e')))
for p,ns in [('bs1',('C3','Eb3','F#3')),('bs2',('G2','G2','G2')),('hn12',('G4+D5','Bb4+D5','A4+C#5')),('hn34',('G4+D5','Bb4+D5','A4+C#5')),('tr1',('G5','G5','G5')),('tr2',('D5','F5','E5')),('tr3',('B4','D5','B4')),('tb1',('A3','C4','A3')),('tb2',('Eb3','G3','F#3')),('bt',('G2','G2','G2')),('tu',('G1','G1','G1'))]:
 for m,n in zip((322,323,324),ns):put(p,m,f'{n}:h. {n}:e:acc {n}:e:acc' if m!=324 else n+':w')
 wedge(p,324,'diminuendo',12);wedge(p,324,'stop',15)
for p,a,b,c,d,e in [('hn12','A3','F4','E4','D4','G4'),('hn34','A3','F4','E4','D4','G4'),('tb1','D3','Bb3','A3','G3','C4'),('tb2','D3','Bb3','A3','G3','C4'),('bt','D2','Bb2','A2','G2','C3')]:
 put(p,325,'r:h '+a+':h');dynamics(p,325,'f',8)
 put(p,326,join(tri(f'{b}:e {c}:e {d}:e'),tri(f'{c}:e {b}:e {e}:e:ts'),seq(e+':h:te')))
for p,n in [('fl1','F6'),('ob1','G5'),('ob2','D5'),('cl1','C5'),('cl2','E4'),('bs1','G3'),('bs2','G2'),('hn12','F4+D5'),('hn34','D4+D5'),('tr1','G5'),('tr2','E5'),('tr3','C5'),('tb1','G3'),('tb2','D3'),('bt','A2'),('tu','G1')]:
 put(p,327,n+':w:ts');put(p,328,n+':h:te '+n+':q:ten r:q');dynamics(p,327,'fp');wedge(p,327,'crescendo');wedge(p,328,'stop',8);dynamics(p,328,'ff',8)
put('fl2',328,'r:h F6:q:ten r:q');dynamics('fl2',328,'ff',8)
# End chord spot audit: staff-spacing/ledger check PDF149 (printed148), endings.
for p,n in [('fl1','G6'),('tr1','A5'),('bt','Bb2')]:
 put(p,327,n+':w:ts');put(p,328,n+':h:te '+n+':q:ten r:q')
put('fl2',328,'r:h G6:q:ten r:q')
