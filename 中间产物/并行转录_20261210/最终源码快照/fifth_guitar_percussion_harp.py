# PDF140 mm239–246, remaining percussion, harp and electric guitar.
for measure, lo, mid, high in ((239,'G3','D4','A4'), (241,'A3','E4','B4'), (243,'B3','F#4','C#5')):
 put('gt',measure,f'{lo}:e:st {lo}:e:st {mid}:e:ten {lo}:e:st {high}:e:ten {lo}:e:st')
 put('gt',measure+1,f'{mid}:e:st {lo}:e:st {high}:e:ten {lo}:e:st {mid}:e:ten {lo}:e:st')
put('ti',246,'E3:h.')
data['ti'][246][1][0]['trill']=True
put('cy',246,'u:h.:tr:ts')
for p in ('ti','cy'):
 dynamics(p,246,'mp');wedge(p,246,'crescendo');wedge(p,246,'stop',12)
put('hp',246,seq('B2:e')+[{'forward':True,'dur':10}],2)
words('hp',246,'gliss. ↑',0,2)
dynamics('hp',246,'mp',0,2);wedge('hp',246,'crescendo',0,2);wedge('hp',246,'stop',12,2);dynamics('hp',246,'f',12,2)
