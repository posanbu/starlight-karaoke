# Scanned score, PDF pp154-155; p154 complete, p155 m38-41 complete.
# Empty staves/bars reviewed: m33-35 all; others not listed here in 33-41 rest.
for _p,_s in [('ti','F#2:w:tr'),('cy','u:w:tr')]:
    put(_p,36,_s)
    dynamics(_p,36,'mp');wedge(_p,36,'crescendo',1)
    wedge(_p,36,'stop',16);dynamics(_p,36,'ff',16)
put('hp',36,seq('r:h')+harp_run('F#6 E6 D6 C#6 Bb5 A#5 G5')+[forward(Fraction(9,2))])
dynamics('hp',36,'f',8);words('hp',36,'gliss. ↓',12)
put('bd',37,'u:w');words('bd',37,'Wind Chimes');dynamics('bd',37,'p')
# A waved trail spans the measure for the wind chimes; not an extra strike.
put('hp',39,harp_run('E3 F#3 G3 A3 B3 C#4 D4')+[forward(Fraction(25,2))],2)
dynamics('hp',39,'mf',0,2);words('hp',39,'gliss. ↑   gliss. ↑',4,2)
bars('ti',40,'B2:w:tr:ts | B2:h:tr:te')
dynamics('ti',40,'sfp');wedge('ti',40,'crescendo',1);wedge('ti',41,'stop',8);dynamics('ti',41,'f',8)
bars('cy',40,'r:h u:h:tr:ts | u:h:tr:te')
dynamics('cy',40,'mp',8);wedge('cy',40,'crescendo',9);wedge('cy',41,'stop',8);dynamics('cy',41,'ff',8)
put('bells',40,'r:h B4:h:ls');dynamics('bells',40,'ff',8)
put('hp',41,harp_run('D6 C#6 B5 A5 G5 F#5 E5')+[forward(Fraction(9,2))])
dynamics('hp',41,'f');words('hp',41,'gliss. ↓',4)
put('tam',42,'u:w');words('tam',42,'Tam-tam');dynamics('tam',42,'fff')
put('gt',42,'E5:s F#5:e E5:s F#5:e E5:s F#5:s:ts F#5:s:te E5:s F#5:e r:q')
words('gt',42,'(F♯5)　Heavyな歪みサウンドで')
# PDF p156 upper and lower, m43-52 (each 5 printed bars).
_gmain='E5:s F#5:e E5:s F#5:e E5:s F#5:s:ts F#5:s:te E5:s F#5:e'
_galt='E5:s F#5:e E5:s F#5:e E5:s F#5:s:ts F#5:s:te G5:e F#5:s:ts F#5:e:te E#5:e'
for _m in (43,47,52):
    put('gt',_m,_gmain+' G5:q')
for _m in (44,46,48,51):
    put('gt',_m,_gmain+' r:q')
put('gt',45,_galt)
put('gt',49,'E5:s F#5:e E5:s F#5:e E5:s F#5:s:ts F#5:s:te G5:e A5:s:ts A5:e:te A5:e')
put('gt',50,'F#6:e F#7:e F#6:s E7:e F#6:s B6:e F#6:s C#7:s:ts C#7:s:te F#6:s E7:e')
for _m in (46,51):
    put('ti',_m,'F#2:s:gr F#2:s:gr F#2:q r:q r:h')
    dynamics('ti',_m,'f')
put('cy',50,'u:w:tr');dynamics('cy',50,'p');wedge('cy',50,'crescendo',1);wedge('cy',50,'stop',16);dynamics('cy',50,'f',16);words('cy',50,'stop',15)
put('tam',51,'u:w');dynamics('tam',51,'ff')
# PDF pp157–160.
for _m in (53,55,57):put('gt',_m,_gmain+' r:q')
put('gt',54,_galt)
put('gt',56,_gmain+' G5:q')
put('gt',58,'E5:s F#5:e E5:s F#5:e E5:s F#5:s:ts F#5:s:te G5:e A5:s:ts A5:e:te A5:e')
put('ti',55,'F#2:s:gr F#2:s:gr F#2:q r:q r:h');dynamics('ti',55,'f')
put('hp',54,harp_run('Gb3 Ab3 B3 Cb4 D4 E#4 F4')+[forward(Fraction(25,2))],2)
dynamics('hp',54,'mf',0,2);words('hp',54,'gliss. ↑   gliss. ↑',4,2)
for _m in (55,56,57,58):put('bells',_m,'r:q F#4:q r:q F#4:q')
dynamics('bells',55,'ff',4)
for _m in (59,60,61,62):
    put('bd',_m,'u:q r:q u:q r:q')
words('bd',59,'B.D.');dynamics('bd',59,'f')
bars('gt',59,'F5:h F#5:h | G5:h A5:h | F5:h F#5:h | G5:h A5:h')
bars('bells',61,'C#5:h C5:h | B4:h Bb4:h');dynamics('bells',61,'ff')
put('hp',62,harp_run('E6 D6 C#6 B5 Ab5 Gb5 F5')+[forward(Fraction(25,2))]);dynamics('hp',62,'ff');words('hp',62,'gliss. ↓   gliss. ↓',4)
bars('cy',62,'u:w:tr:ts | u:q:te:ls r:q r:h');dynamics('cy',62,'p');wedge('cy',62,'crescendo',1);wedge('cy',62,'stop',16);dynamics('cy',63,'f')
put('tam',63,'u:w');dynamics('tam',63,'mf')
_ga='G5:s A5:e G5:s A5:e G5:s A5:s:ts A5:s:te G5:s A5:e'
_gb='G5:s A5:e G5:s A5:e G5:s A5:s:ts A5:s:te Bb5:e C6:s:ts C6:e:te C6:e'
for _m in (63,65,67,69,71,73):put('gt',_m,_ga+' r:q')
for _m in (64,68,72):put('gt',_m,_ga+' Bb5:q')
for _m in (66,70):put('gt',_m,_gb)
words('gt',63,'(A5)　Mute →　抑えめなダイナミクスで')
for _m in (67,72,76):
    put('hp',_m,'A3:h r:h',2);put('hp',_m,'r:h Eb6:h')
    put('hp',_m+1,'A3:q r:q r:h',2)
    words('hp',_m,'全音音階　gliss. ↑↓',0,2)
    data['hp'][_m][2][0]['gliss_start']=True
    data['hp'][_m][1][1]['gliss_stop']=True
    data['hp'][_m][1][1]['gliss_start']=True
    data['hp'][_m+1][2][0]['gliss_stop']=True
for _m in range(71,77):put('bd',_m,'u:q:ls r:q r:h')
dynamics('bd',71,'mf')
for _m,_d in [(71,'mf'),(75,'f')]:
    put('tam',_m,'u:w');dynamics('tam',_m,_d)
put('cy',75,'r:h u:h:ls');words('cy',75,'Crash Cymbals');dynamics('cy',75,'f',8)
bars('bells',71,'G5:w:acc | F5:w:acc | E5:w:acc | Eb5:w:acc | D5:w:acc | C#5:w:acc');dynamics('bells',71,'f')
put('gt',74,'G5:s A5:e G5:s A5:e G5:s A5:s F6:h');words('gt',74,'gliss.',8)
bars('gt',75,'D6:w | C#6:w');words('gt',75,'D5　E.Gt. Solo in →　Mute Off')
# PDF pp161–162
for _m in (77,78):put('bd',_m,'u:q:ls r:q r:h')
put('bd',79,'u:q:ls r:q r:q u:q:ls')
put('bd',80,'r:h u:q:ls r:q')
put('bd',81,'u:w:tr');wedge('bd',81,'crescendo',1);wedge('bd',81,'stop',16);dynamics('bd',81,'ff',16)
bars('bells',77,'C5:w:acc | Bb4:w:acc | A4:h.:acc G4:q:acc:ts | G4:h:te F4:h:acc:ls')
wedge('bells',79,'diminuendo',12);wedge('bells',80,'stop',8)
bars('gt',77,'C6:w | Bb5:w | A5:h. G5:q:ts | G5:h:te F5:h:ts | F5:w:te')
words('gt',81,'← E.Gt. Solo out',10)
put('hp',81,'A3:h r:h',2);put('hp',81,'r:h Eb6:h')
words('hp',81,'全音音階　gliss. ↑↓',0,2)
data['hp'][81][2][0]['gliss_start']=True;data['hp'][81][1][1]['gliss_stop']=True
words('hp',81,'gliss. ↓',12)
for _m,_s in [(82,_gmain+' r:q'),(83,_gmain+' G5:q'),(84,_gmain+' r:q'),(85,_galt),(86,_gmain+' r:q')]:put('gt',_m,_s)
put('ti',86,'F#2:s:gr F#2:s:gr F#2:q r:q r:h')
put('bd',86,'u:q:ls r:q r:h')
for _p in ('cy','tam'):put(_p,86,'u:w:ls')
for _p in ('ti','bd','cy','tam'):dynamics(_p,86,'f')
put('bells',86,'r:q F#4:q r:q F#4:q');dynamics('bells',86,'ff',4)
# p163–165.
import copy as _cp
for _m,_old in zip(range(87,94),range(52,59)):
    data['gt'][_m]=_cp.deepcopy(data['gt'][_old])
    put('bells',_m,'r:q F#4:q r:q F#4:q')
data['hp'][89]=_cp.deepcopy(data['hp'][54])
for _p in ('ti','bd','cy','tam'):data[_p][90]=_cp.deepcopy(data[_p][86])
bars('ti',94,'r:h D3:h:tr:ts | D3:h:tr:te')
bars('cy',94,'r:h u:h:tr:ts | u:h:tr:te:ts')
for _p in ('cy','ti'):
    dynamics(_p,94,'p',8);wedge(_p,94,'crescendo',8);wedge(_p,95,'stop',8)
words('cy',94,'S.Cym.',4)
for _m in (96,98):put('ti',_m,'G2:q r:q r:h')
put('ti',99,'G2:q r:q G2:q r:q');put('ti',100,'G2:s:gr G2:s:gr G2:q r:q r:h');dynamics('ti',96,'f')
for _m in range(96,101):
    put('bd',_m,'u:w:tr:ts' if _m==96 else 'u:w:tr:te:ts')
words('bd',96,'Triangle');dynamics('bd',96,'f')
for _m in (96,100):
    put('cy',_m,'u:q:te:ls r:q r:h' if _m==96 else 'u:q:ls r:q r:h');dynamics('cy',_m,'f')
    put('tam',_m,'u:w:ls');dynamics('tam',_m,'ff')
bars('bells',96,'G5:w | D5:h G5:h | F5:w | E5:h C5:h | G5:w')
# Rhythmic guitar chord slashes: a single display pitch, with each printed chord named.
bars('gt',96,'B4:w:slash:ts | B4:h.:slash:te:ts B4:e:slash:te B4:s:slash B4:s:slash | B4:w:slash | B4:h:slash B4:q.:slash B4:s:slash B4:s:slash | B4:w:slash:ts')
for _m,_s in [(96,'G　派手に、ドラマチックに！'),(98,'Dm7/G'),(99,'C/G'),(100,'G')]:words('gt',_m,_s)
# pp166–171, bars 101–126
for _m in range(101,108):put('bd',_m,'u:w:tr:te:ts' if _m<107 else 'u:w:tr:te')
for _m,_old in [(102,98),(103,99),(104,100),(106,100),(109,100)]:data['ti'][_m]=_cp.deepcopy(data['ti'][_old])
put('ti',107,'G2:w:tr');dynamics('ti',107,'p');wedge('ti',107,'crescendo',1);wedge('ti',107,'stop',16);dynamics('ti',107,'f',16)
for _p in ('cy','tam'):data[_p][103]=_cp.deepcopy(data[_p][100])
bars('bells',101,'D5:h G5:h | F5:w | E5:h C5:h | r:h Eb5:h | Bb4:h Eb5:h | r:h F5:h | C5:h F5:h')
for _m,_old in [(101,97),(102,98),(103,99),(105,99)]:data['gt'][_m]=_cp.deepcopy(data['gt'][_old])
for _m,_txt in [(104,'Eb/G'),(106,'F/G'),(107,'')]:
    put('gt',_m,'B4:w:slash')
    if _txt:words('gt',_m,_txt)
put('gt',108,'r:h B4:h:slash');words('gt',108,'bend ↓↑',8)
for _m in range(109,123):put('tam',_m,' '.join(['u:s']*16))
words('tam',109,'Tambourine');dynamics('tam',109,'f')
_sl1='B4:e:slash B4:e:slash B4:e.:slash B4:s:slash B4:e:slash B4:e:slash B4:e:slash B4:e:slash:ts'
_sl2='B4:e:slash:te B4:e:slash B4:e.:slash B4:s:slash B4:s:slash B4:s:slash B4:e:slash B4:e:slash B4:e:slash'
put('gt',109,_sl1);put('gt',110,_sl2)
words('gt',109,'G　Funkyに！');words('gt',109,'B♭',14)
# Blank staff with chord symbols only, printed “simile” explicitly: do not invent performance.
for _m in (111,115,119):
    words('gt',_m,'C　simile');words('gt',_m,'E♭',14)
    words('gt',_m+1,'F',8)
for _m in (113,117,121):words('gt',_m,'G');words('gt',_m,'B♭',14)
put('gt',122,'B4:e:slash B4:e:slash B4:e.:slash B4:s:slash B4:s:slash B4:s:slash B4:q.:slash');words('gt',122,'gliss. ↓',12)
put('gt',123,'B4:e:slash:acc r:e B4:h.:slash:ts');put('gt',124,'B4:w:slash:te');words('gt',123,'C')
for _m in (117,119):put('bells',_m,'G4:w')
bars('ti',123,'C3:q C3:h.:tr:ts | C3:w:tr:te')
bars('bd',123,'u:q u:h.:tr:ts | u:w:tr:te')
put('cy',123,'u:q u:h.:acc:ls');words('cy',123,'C.Cyms.')
for _p in ('ti','bd','cy'):dynamics(_p,123,'f')
put('bells',123,'r:q C5:h.:ls');dynamics('bells',123,'f',4)
put('hp',123,seq('r:q')+harp_run('G6 F6 E6 D6 C6 B5 A5')+[forward(Fraction(17,2))]);dynamics('hp',123,'f',4);words('hp',123,'gliss. ↓　gliss. ↓',8)
# pp172-173, mm127-136
bars('cy',128,'u:w:tr:ts | u:q:te:ls r:q r:h')
words('cy',128,'S.Cym.');dynamics('cy',128,'p');wedge('cy',128,'crescendo',1);wedge('cy',128,'stop',16);dynamics('cy',129,'f')
put('ti',132,'G2:w:tr');dynamics('ti',132,'p');wedge('ti',132,'crescendo',1);wedge('ti',132,'stop',16)
put('ti',133,'G2:q r:q r:h');dynamics('ti',133,'f')
for _m in (134,136):put('ti',_m,'r:e G2:e D3:q G2:e G2:s D3:s r:s G2:s D3:e')
for _m in (133,135):put('cy',_m,'u:w:ls')
words('cy',133,'C.Cyms.');dynamics('cy',133,'f')
put('gt',128,'r:h r:q r:e B4:s:slash B4:s:slash')
for _m,_sym in ((129,'G'),(130,'Dm7/G'),(131,'C/G')):
    put('gt',_m,'B4:w:slash');words('gt',_m,_sym)
put('gt',132,'B4:h:slash B4:h:slash');words('gt',132,'E♭/G');words('gt',132,'F/G　bend ↓↑',8)
bars('gt',133,'G5:e r:e B5:e r:e C6:e. Db6:s r:e D6:e | r:e G5:e Eb5:e r:e E5:e. F5:s r:e F#5:e | G5:e r:e B5:e r:e C6:e. Db6:s r:e D6:e | r:e G6:e E6:e r:e F6:e. E6:s r:e D6:e')
words('gt',133,'C　E.Gt. Solo in →');words('gt',136,'← E.Gt. Solo out',10)
# pp174-175, m137-146
bars('ti',137,'G2:h:tr:ts | G2:w:tr:te | G2:q r:q r:h')
dynamics('ti',137,'mf');wedge('ti',137,'crescendo',1);wedge('ti',138,'stop',16);dynamics('ti',139,'f')
put('ti',143,'G2:s:gr G2:s:gr G2:q r:q r:h');dynamics('ti',143,'f')
_bell_phrase='G4:h.:ts G4:e:te Bb4:e:ts | Bb4:w:te | C5:h.:ts C5:e:te Eb5:e:ts | Eb5:w:te'
for _m in (139,143):
    bars('bells',_m,_bell_phrase);dynamics('bells',_m,'f')
put('hp',137,harp_run('G6 F6 E6 D6 C6 Bb5 A5')+[forward(Fraction(9,2))]);dynamics('hp',137,'f');words('hp',137,'gliss. ↓',3)
bars('gt',139,'B4:h.:slash:ts B4:e:slash:te B4:e:slash:ts | B4:h.:slash:te:ts B4:e:slash:te B4:e:slash | B4:h:slash:ts B4:e:slash:te B4:e:slash B4:e:slash B4:e:slash:ts | B4:q.:slash:te:ts B4:s:slash:te B4:s:slash B4:h:slash')
for _m,_o,_w in ((139,0,'G'),(139,14,'Gm/F'),(141,0,'C/E'),(141,14,'E♭'),(142,8,'bend ↓↑'),(143,0,'G'),(143,14,'B♭'),(145,0,'C　simile'),(145,14,'E♭'),(146,8,'F')): words('gt',_m,_w,_o)
put('gt',143,_sl1);put('gt',144,_sl2)
# pp176-177 (m147-155)
bars('bells',147,_bell_phrase);dynamics('bells',147,'f')
for _m in range(147,151):put('tam',_m,' '.join(['u:s']*16))
dynamics('tam',147,'f')
for _m,_w in ((147,'G'),(149,'C')):
    put('gt',_m,[forward(14)]+seq('B4:e:slash:ls'));words('gt',_m,_w);words('gt',_m,'B♭' if _m==147 else 'E♭',14)
put('gt',150,'B4:e:slash B4:e:slash B4:e.:slash B4:s:slash B4:h:slash');words('gt',150,'F　bend ↓↑',8)
put('ti',150,'G2:w:tr');dynamics('ti',150,'mp');wedge('ti',150,'crescendo',1);wedge('ti',150,'stop',16)
for _m in (151,153):put('ti',_m,'G2:q r:q r:h')
put('ti',154,'G2:q r:q G2:q r:q');put('ti',155,'G2:s:gr G2:s:gr G2:q r:q r:h')
for _m in range(151,156):put('bd',_m,'u:w:tr:ts' if _m==151 else 'u:w:tr:te:ts')
dynamics('bd',151,'f')
for _m in (151,155):put('cy',_m,'u:q:ls r:q r:h');dynamics('cy',_m,'f')
put('tam',155,'u:w:ls');words('tam',155,'T-tam');dynamics('tam',155,'ff')
bars('bells',151,'G5:w | D5:h G5:h | F5:w | E5:h C5:h | G5:w')
put('hp',154,harp_run('G6 F6 E6 D6 C6 Bb5 A5')+[forward(Fraction(25,2))]);dynamics('hp',154,'f');words('hp',154,'gliss. ↓　gliss. ↓',5)
bars('gt',151,'B4:w:slash:ts | B4:h.:slash:te:ts B4:e:slash:te B4:s:slash B4:s:slash | B4:w:slash | B4:h:slash B4:q.:slash B4:s:slash B4:s:slash | B4:w:slash:ts')
for _m,_w in ((151,'G'),(153,'Dm7/G'),(154,'C/G'),(155,'G')):words('gt',_m,_w)
# pp178-179, m156-163
for _m in range(156,163):put('bd',_m,'u:w:tr:te' if _m==162 else 'u:w:tr:te:ts')
for _m,_src in ((157,153),(158,154),(159,155),(161,155)):data['ti'][_m]=_cp.deepcopy(data['ti'][_src])
put('ti',162,'G2:w:tr');dynamics('ti',162,'p');wedge('ti',162,'crescendo',1);wedge('ti',162,'stop',16)
put('ti',163,'C3:q r:q r:h');dynamics('ti',163,'f')
for _p in ('cy','tam'):data[_p][158]=_cp.deepcopy(data[_p][155])
bars('cy',162,'u:w:tr:ts | u:q:te:ls r:q r:h');words('cy',162,'S.Cym.');dynamics('cy',162,'p');wedge('cy',162,'crescendo',1);wedge('cy',162,'stop',16);dynamics('cy',163,'f')
bars('bells',156,'D5:h G5:h | F5:w | E5:h C5:h | r:h Eb5:h | Bb4:h Eb5:h | r:h F5:h | C5:h F5:h | G4:h G4:h')
wedge('bells',163,'diminuendo',0);wedge('bells',163,'stop',16)
put('hp',158,[forward(8)]+seq('D6:h'));put('hp',158,'G3:h r:h',st=2);put('hp',159,'G3:q r:q r:h',st=2);words('hp',158,'gliss. ↑　gliss. ↓')
bars('gt',156,'B4:h.:slash:te:ts B4:e:slash:te B4:s:slash B4:s:slash | B4:w:slash | B4:h:slash B4:q.:slash B4:s:slash B4:s:slash | B4:w:slash | B4:h:slash B4:q.:slash B4:s:slash B4:s:slash | B4:w:slash | B4:h:slash B4:h:slash | B4:w:slash:ts')
for _m,_w in ((157,'Dm7/G'),(158,'C/G'),(159,'E♭/G'),(161,'F/G'),(163,'C5')):words('gt',_m,_w)
# pp180-181 m164-173 (p178 upper harp: natural E on second ledger space)
put('hp',158,[forward(8)]+seq('E6:h'));words('hp',158,'gliss. ↑　gliss. ↓')
for _m in (164,167):
    put('hp',_m,[forward(8)]+seq('E6:h'));put('hp',_m,'G3:h r:h',st=2);put('hp',_m+1,'G3:q r:q r:h',st=2);words('hp',_m,'gliss. ↑　gliss. ↓')
put('bells',164,'G4:h G4:h');wedge('bells',164,'diminuendo',0);wedge('bells',164,'stop',15);dynamics('bells',164,'p',15)
for _m in (171,172,173):put('bells',_m,'r:h B4:h')
dynamics('bells',171,'mf',8)
for _m,_src in ((170,162),(171,163)):data['cy'][_m]=_cp.deepcopy(data['cy'][_src])
bars('gt',164,'B4:w:slash:te:ts | B4:w:slash:te:ts | B4:w:slash:te')
bars('gt',171,'B4:w:slash:ts | B4:w:slash:te | B4:w:slash:ts');words('gt',171,'C　Arpeggio →　Crunch、歪み少なめ＋空間系');words('gt',173,'D')
# pp182–184, m174–189
for _m in range(174,190):put('bells',_m,'r:h B4:h')
put('hp',178,seq('r:q')+harp_run('G3 A3 B3 C4 D4 E4 F#4')+[forward(Fraction(17,2))],2);words('hp',178,'gliss. ↑　gliss. ↑',7,2)
put('hp',179,'G6:q r:q r:h');put('hp',185,'r:h G6:h');words('hp',185,'gliss. ↓',8);dynamics('hp',185,'f',8)
put('ti',186,'F#2:w:tr');dynamics('ti',186,'mp');wedge('ti',186,'crescendo',1);wedge('ti',186,'stop',16)
put('ti',187,'C3:q r:q r:h');dynamics('ti',187,'f')
for _m,_src in ((186,162),(187,163)):data['cy'][_m]=_cp.deepcopy(data['cy'][_src])
for _m in range(174,190):
    put('gt',_m,'B4:w:slash:ts' if _m%2 else 'B4:w:slash:te')
put('gt',186,'B4:h:slash:te B5:h:slash');words('gt',186,'gliss. ↓',9)
for _m,_sym in ((175,'Em'),(177,'D/F♯'),(179,'C'),(181,'D'),(183,'Em'),(185,'D/F♯'),(187,'C　歪み系'),(189,'D')): words('gt',_m,_sym)
# pp185–188 mm190–217. Stage W cutaway: only cymbal/harp shown.
for _m in range(190,195):
    put('bells',_m,'r:h B4:h');put('gt',_m,'B4:w:slash:ts' if _m%2 else 'B4:w:slash:te')
words('gt',191,'Em');words('gt',193,'D/F♯')
for _m in (194,207,215):
    put('hp',_m,'B2:q',st=2);data['hp'][_m][2].append(forward(12));words('hp',_m,'gliss. ↑　gliss. ↑',2,2)
for _a in (194,207,215):
    data['cy'][_a]=_cp.deepcopy(data['cy'][162]);data['cy'][_a+1]=_cp.deepcopy(data['cy'][163])
for _m in (208,216):
    put('ti',_m,'D3:s:gr D3:s:gr D3:q r:q r:h');dynamics('ti',_m,'f')
    put('bd',_m,'u:w:ls');dynamics('bd',_m,'ff')
words('bd',208,'Tam-tam')
_glo1='E4:e G4:e B4:e C5:e B4:e G4:e E4:e G4:e'
_glo2='B4:e C5:e B4:e G4:e E4:e G4:e B4:e C5:e'
for _m in range(208,218):
    put('tam',_m,_glo1 if _m%2==0 else _glo2)
    if _m%2==0:put('bells',_m,'r:h D5:h')
words('tam',208,'Glockenspiel');dynamics('tam',208,'f');dynamics('bells',208,'ff',8)
for _m in range(208,216):put('gt',_m,'B4:w:slash:ts' if _m%2==0 else 'B4:w:slash:te')
put('gt',215,'B4:h:slash:te B4:h:slash');words('gt',215,'bend ↓↑',8)
for _m,_w in ((208,'D　歪み系'),(210,'Em'),(212,'C'),(214,'G'),(216,'D')):words('gt',_m,_w)
for _m in (216,217):put('gt',_m,' '.join(['B4:q:slash']*4))
words('gt',216,'D')
# pp189-191, mm218-232.
for _m in range(218,233):
    put('tam',_m,_glo1 if _m%2==0 else _glo2)
    if _m%2==0:put('bells',_m,'r:h D5:h')
    put('gt',_m,' '.join(['B4:q:slash']*4))
for _m,_sym in ((218,'Em'),(220,'C'),(222,'G'),(224,'D'),(226,'Em'),(228,'C'),(230,'G'),(232,'D')):words('gt',_m,_sym)
for _m in (223,231):
    put('hp',_m,seq('G2:q')+[forward(12)],2);words('hp',_m,'gliss. ↑　gliss. ↑　gliss. ↑',2,2)
    data['cy'][_m]=_cp.deepcopy(data['cy'][162]);data['cy'][_m+1]=_cp.deepcopy(data['cy'][163])
    for _p in ('ti','bd'):data[_p][_m+1]=_cp.deepcopy(data[_p][216])
# pp192–194, m233–247
for _m in range(233,248):
    put('tam',_m,_glo1 if _m%2==0 else _glo2)
    if _m<240:
        put('gt',_m,' '.join(['B4:q:slash']*4))
        if _m%2==0:put('bells',_m,'r:h D5:h')
    else:
        put('gt',_m,'B4:w:slash:ts' if _m%2==0 else 'B4:w:slash:te')
put('gt',247,'B4:h:slash:te B4:h:slash');words('gt',247,'bend ↓↑',8)
for _m,_w in ((234,'Em'),(236,'C'),(238,'G'),(240,'D'),(242,'Em'),(244,'C'),(246,'G')):words('gt',_m,_w)
for _m in (239,247):
    for _p in ('hp','cy'):data[_p][_m]=_cp.deepcopy(data[_p][231])
for _p in ('cy','ti','bd'):data[_p][240]=_cp.deepcopy(data[_p][232])
data['ti'][247]=_cp.deepcopy(data['ti'][162])
# pp195–198, mm248–272 end.
for _m in range(248,272):put('tam',_m,_glo1 if _m%2==0 else _glo2)
put('tam',271,_glo2+':ts');put('tam',272,'C5:w:te')
words('tam',265,'poco a poco dim.');words('tam',271,'morendo')
for _m in range(248,257,2):put('bells',_m,'r:h D5:h')
for _m in (248,256):
    put('ti',_m,'D3:q r:q r:h');dynamics('ti',_m,'f');data['bd'][_m]=_cp.deepcopy(data['bd'][216]);data['cy'][_m]=_cp.deepcopy(data['cy'][163])
data['ti'][255]=_cp.deepcopy(data['ti'][162]);data['cy'][255]=_cp.deepcopy(data['cy'][162]);data['cy'][263]=_cp.deepcopy(data['cy'][162]);data['cy'][264]=_cp.deepcopy(data['cy'][163])
for _m in (260,264):
    put('bd',_m,'u:w:ls');dynamics('bd',_m,'ff' if _m==260 else 'mf')
words('bd',260,'w/triangle beater')
for _m in (254,263):
    put('hp',_m,'G6:w');words('hp',_m,'gliss. ↓　gliss. ↓')
wedge('hp',263,'diminuendo',0,2);wedge('hp',263,'stop',16,2)
data['hp'][255]=_cp.deepcopy(data['hp'][231])
put('hp',258,[forward(8)]+seq('G5:h'));put('hp',258,'C3:h r:h',2);put('hp',259,'C3:q r:q r:h',2);words('hp',258,'gliss. ↑　gliss. ↓')
for _m in range(248,256):put('gt',_m,' '.join(['B4:q:slash']*4))
for _m,_s in ((248,'D　E.Gt. Solo in →'),(250,'Em'),(252,'C'),(254,'G'),(255,'← E.Gt. Solo out')):words('gt',_m,_s)
bars('gt',256,'B4:w:slash:ts | B4:w:slash:te:ts | B4:w:slash:te:ts | B4:w:slash:te');words('gt',256,'D5')
put('gt',263,'r:h B5:h:slash');words('gt',263,'gliss. ↓',8)
for _m in range(264,270):put('gt',_m,'B4:w:slash:ts' if _m==264 else 'B4:w:slash:te' if _m==269 else 'B4:w:slash:te:ts')
words('gt',264,'C5')
# Instrument-change timeline: bd m37 Wind Chimes, m59 B.D., m96 Triangle,
# m208 Tam-tam, m260 w/triangle beater (same tam-tam).
# cy m75 Crash Cymbals, m94 S.Cym., m123 C.Cyms., m128 S.Cym.,
# m133 C.Cyms., m162 S.Cym. to end.
# tam m42 Tam-tam, m109 Tambourine, m155 T-tam, m208 Glockenspiel to end.
# Glockenspiel: pitches above are WRITTEN. Printed G2, five lines, one sharp;
# convention and the other score builders: sounding two octaves above written.
data['tam'][208][1].insert(0,{'clef':'G2','dur':0});STAFF_LINES_CHANGES['tam',208]=5
TRANSPOSE_CHANGES['tam',208]=(0,0,2);SOUND_PROGRAM_CHANGES['tam',208]=10
