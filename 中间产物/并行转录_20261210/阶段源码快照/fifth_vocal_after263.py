# Fifth song vocals from original PDF 143–149, measures 264–328.
def _fifth_sung(pid,m,notes,ls):
    put(pid,m,notes)
    lyrics(pid,m,ls.split(' ') if isinstance(ls,str) else ls)
_fifth_sung('vo2',264,'B4:h r:e G4:e','と ずっ')
_fifth_sung('vo1',265,'r:q r:q r:e E4:e','こ')
_fifth_sung('vo2',265,'B4:h r:e E4:e','と こ')
for pid in ('vo1','vo2'):
    _fifth_sung(pid,266,'F#4:q G4:q A4:q','の わ たし')
    _fifth_sung(pid,267,'G4:s G4:s E4:e:ts E4:h:te:ts',['だ','け','を',''])
    put(pid,268,'E4:h.:te')
    _fifth_sung(pid,269,'r:q r:q E4:q','み')
    _fifth_sung(pid,270,'B4:q A4:q. C5:e','て れ ば')
    _fifth_sung(pid,271,'C5:e B4:e:ts B4:h:te:ts',['いい','の',''])
    put(pid,272,'B4:h.:te')
_fifth_sung('vo1',286,'r:q r:q E4:q','ぶ')
for mm,notes,ls in [
 (287,'Bb4:q A4:q. Bb4:e','た い の'),
 (288,'D4:h F4:q','う え'),(289,'F4:h G4:q','な ら'),
 (290,'Eb4:h Eb4:q','ば あ'),(291,'C5:q Bb4:q. C5:e','な た の'),
 (292,'F4:h Eb4:q','ま え'),(293,'Eb4:h D4:e Eb4:e','で な ら'),(294,'D4:h r:q','ば'),
 (295,'r:q r:q C4:q','さ'),(296,'G4:q F4:e G4:e C4:q','ら け だ そう'),
 (297,'r:q r:q r:e C4:e','な'),(298,'Eb4:q F4:q G4:q','に も か'),
 (299,'A4:h r:e Bb4:s Bb4:s','も す べ'),(300,'A4:h r:e C5:s C5:s','て す べ'),
 (301,'A4:h.:ts','て'),(302,'A4:q:te r:q D4:q',['','い']),
]:_fifth_sung('vo1',mm,notes,ls)
for mm,notes,ls in [
 (294,'r:q r:q C4:q','み'),(295,'F4:q Eb4:e D4:e Eb4:q:ts','に く く て'),
 (296,'Eb4:h:te Eb4:q',['','う']),(297,'C5:q Bb4:e A4:e A4:q:ts','つ く し い'),
 (298,'A4:h.:te',['']),(302,'r:q r:q D4:q','い'),
]:_fifth_sung('vo2',mm,notes,ls)
for pid in ('vo1','vo2'):
    for mm,notes,ls in [
      (303,'Bb4:q A4:q. Bb4:e','つ ま で'),(304,'D4:h D4:q','も い'),
      (305,'Bb4:q A4:q. Bb4:e','つ ま で'),(306,'C5:h r:e Bb4:e','も けん'),
      (307,'C5:h F4:q','を ま'),(308,'F4:q D5:q C5:q','じ え て'),
      (309,'C5:q D5:q. Eb5:e','い た く'),(310,'D5:h.','て'),
      (315,'r:q r:q D4:q','あ'),(316,'D5:h r:q C5:q','あ あ'),
      (317,'Bb4:q A4:q G4:h:ts','な た は…！'),
    ]:_fifth_sung(pid,mm,notes,ls)
    put(pid,318,'G4:h.:te')
_fifth_sung('vo2',311,'Bb4:h Bb4:e A4:e','ふ た り')
_fifth_sung('vo2',312,'Bb4:q C5:q Bb4:q','に は ラ')
_fifth_sung('vo2',313,tri('A4:q Bb4:q A4:q'),'イ バ ル')
_fifth_sung('vo2',314,'A4:h.','を')
# mm319–328 both singers tacet.
