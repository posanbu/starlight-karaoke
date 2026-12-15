"""检查谱面快照、片段时间范围、逐音数据、重唱交集及 ASS 字幕。"""
from pathlib import Path
import json,csv,hashlib,re
from collections import Counter,defaultdict
root=Path(__file__).resolve().parents[1]
raw=root/'原始对齐'
time=root/'时间轴'
def ls(p):
 with p.open(encoding='utf-8-sig')as f:return list(csv.reader(f))[1:]
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def ms(t):
 h,m,s,c=map(int,re.split(r'[:.]',t))
 return ((h*60+m)*60+s)*100+c
clips=ls(raw/'片段.csv');assert len(clips)==62
counts=Counter();results=[]
for i,first,last,a,b,fn in clips:
 assert 0<=int(a)<int(b)
 assert json.loads((raw/f'识别/{fn}.json').read_bytes().decode('latin1'))['transcription']
palette={v[0]:v[1:] for v in ls(root/'工具/代表色.csv')}
pieces=ls(time/'逐字提示.csv')
byline=defaultdict(list)
for r in pieces:byline[r[2]].append(r)
assert len(palette)==9
old={(int(r[4]),int(r[0]),int(r[1])):r for r in ls(raw/'SSS逐音分唱.csv')}
# 入选五线谱的每个音都可在器乐实音中查到，包含时值、起止、原拼写与连线。
allNotes={tuple(r[:8]+r[9:12]+r[13:14]) for r in ls(time/'器乐实音.csv')}
barTimes={(int(i),int(m)):(int(h),int(a),int(b)) for i,m,h,a,b,*_ in ls(time/'小节.csv') if a and b}
melody=ls(time/'器乐旋律.csv')
assert len({tuple(r[:3])for r in melody})==len(melody)
assert all(tuple(r)in allNotes for r in melody)
selection={}
for i,a,b,staff,desc in ls(root/'工具/器乐选句.csv'):
 assert desc and int(a)<=int(b)
 for m in range(int(a),int(b)+1):
  assert (int(i),m)not in selection
  selection[int(i),m]=list(map(int,staff.split(',')))
# 缩谱只允许从实音表取音，谱面调号按本曲的和声分段计算。验证离线页面内嵌的制谱库。
engraver=(root/'工具/vexflow-4.2.5/vexflow-bravura.js').read_bytes()
assert hashlib.sha256(engraver).hexdigest()=='5f3b1d3f56bc630f9bab16c9414ec1270c53fdef1f1482e72b0e3b95102d3dc5'
html=(root/'跟唱与和声试听.html').read_bytes()
assert engraver.split(b'//# sourceMappingURL=')[0] in html
assert (root/'工具/旋律谱.js').read_bytes() in html and b'/*VEXFLOW*/'not in html
for name in ('播放器.css','播放器.js'):
 assert (root/'工具'/name).read_bytes() in html
assert b'./assets/' not in html and b'id="manual"' not in html
payload=html.split(b'const data=',1)[1].split(b';\n',1)[0]
songs=json.loads(payload)
assert len(songs)==6
for song in range(1,7):
 player=songs[song-1]
 assert player['id']==song and player['audio']==f'../../docs/audio/{song:02d}.mp3'
 assert player['starts']=={m:int(a) for i,m,n,a,b,fn in clips if int(i)==song}
 clock=[[int(a),int(b)] for i,a,b,why in ls(root/'工具/器乐跟谱校时.csv') if int(i)==song and why]
 duration=read(time/f'{song:02d}.json')['duration_ms']
 seq=[[0,0],*clock,[duration,duration]]
 assert clock and all(a<c and b<d for (a,b),(c,d)in zip(seq,seq[1:]))
 assert ('"staffClock":'+json.dumps(seq,separators=(',',':'))).encode()in html
available={r[:8]+r[9:]for r in allNotes}
reduction=ls(time/'器乐缩谱.csv')
# 从实音表独立复算每件乐器的休止，和时间轴互查。相同时间的和弦按整体处理。
release={};rests={};rawnames={}
for r in ls(time/'器乐实音.csv'):
 i,m,t,h,a,b,s=map(int,r[:7]);part=(i,r[9])
 rawnames[i,s,a]=part
 if (part,a)not in rests:
  rests[part,a]=max(0,a-release[part]) if part in release else None
 release[part]=max(b,release.get(part,b))
actions=ls(time/'乐器进入.csv')
assert len(actions)==len({(i,s,a)for i,m,t,a,s,*tail in actions})
marks={}
for i,m,t,a,s,name,kind,reason,gap in actions:
 i,m,t,a,s=map(int,(i,m,t,a,s))
 part=rawnames[i,s,a]
 assert (int(gap) if gap else None)==rests[part,a]
 assert kind in ('进入','浮出')
 if kind=='进入':assert not gap or int(gap)>=250
 else:assert gap
 marks[i,m,s,a]=(t,name,'enter'if kind=='进入'else 'rise')
 counts['乐器'+kind]+=1
for m,s,at,action in [(4,28,10980,'enter'),(9,26,24050,'rise'),(10,3,28370,'enter'),(17,3,47030,'rise'),(19,20,52850,'rise'),(19,5,52850,'enter')]:
 assert marks[6,m,s,at][2]==action
prefs={}
for sid,lo,hi,seq,desc in ls(root/'工具/缩谱编配.csv'):
 for bar in range(int(lo),int(hi)+1):
  assert (int(sid),bar)not in prefs
  prefs[int(sid),bar]=(int(lo),[int(v)for v in re.split(r'[,/]',seq)if v!='-'])
assert set(prefs)==set(selection)
musicalKeys=[(int(r[0]),int(r[1]),'C♭ G♭ D♭ A♭ E♭ B♭ F C G D A E B F♯ C♯'.split().index(r[3])-7)for r in ls(root/'工具/和声分段.csv')]
technique={tuple(map(int,r[:4])):list(map(int,r[4:]))for r in ls(root/'工具/小军鼓奏法.csv')}
drumrows=ls(time/'小军鼓.csv')
for info in read(raw/'音源与总谱.json'):
 i=info['id'];score=read(raw/f'谱面/{i}.json');p=read(time/f'{i:02}.json')
 assert info['audio_sha256']==info['original_hash_field']
 assert p['sha256']==info['score_sha256']==score['sha']
 assert p['id']==i
 assert p['barLengths']==score['length']
 playable=set()
 assert not {b['m']for b in p['staffMusic']}&{b['m']for b in p['backing']}
 for b in p['backing']:
  m=b['m']
  assert b['back']and 1<=len(b['parts'])<=2 and (b['len'],b['a'],b['b'])==barTimes[i,m]
  assert b['staff']==b['parts'][0]['staff'] and b['fifths']==next(f for j,z,f in reversed(musicalKeys)if j==i and z<=m)
  for part in b['parts']:
   for t,h,spelling,midi,tie,start,stop in part['notes']:
    assert tuple(map(str,[i,m,t,h,start,stop,part['staff'],part['voice'],spelling,midi,tie]))in available
    counts['唱段伴奏音头']+=1
  counts['唱段补谱小节']+=1
 for b in p['staffMusic']+p['backing']:
  for part in b['parts']:playable.add((b['m'],part['staff'],part['name']))
 solos=[]
 for j,lo,hi,s,name in ls(root/'工具/独奏提示.csv'):
  if int(j)!=i:continue
  lo,hi,s=map(int,(lo,hi,s))
  assert all((m,s,name)in playable for m in range(lo,hi+1))
  solos.append([lo,hi,s])
 assert p['solos']==solos
 # 小军鼓记录击点，倚音附在后面的主音上。不能把打击乐通道的 38 计入旋律音高。
 rawdrums=Counter((s,m,t,h)for s,m,t,h,n,_,_,_,_,_,play in score['notes']if n==38 and 'Snare Drum'in score['names'][s] and play)
 expected=[]
 for bar in p['snare']:
  m,s=bar['m'],bar['staff']
  assert any(v['m']==m for v in p['staffMusic']+p['backing'])
  length,lo,hi=barTimes[i,m]
  for hit in bar['hits']:
   t,h,a,b,g,r,ac=hit
   assert 0<=t<t+h<=length and max(abs(x-(lo+(hi-lo)*z/length))for x,z in [(a,t),(b,t+h)])<=1
   assert [r,ac]==technique.pop((i,s,m,t),[0,0])
   rawdrums[s,m,t,h]-=1
   if g:rawdrums[s,m,t,0]-=g
   expected.append(list(map(str,[i,s,m,*hit])))
   counts['小军鼓音头']+=1;counts['小军鼓倚音']+=g
   counts['小军鼓滚奏']+=int(r>0);counts['小军鼓重音']+=ac
 assert not any(rawdrums.values())
 assert expected==[r for r in drumrows if int(r[0])==i]
 assert hashlib.sha256((root/f'../../docs/audio/{i:02}.mp3').read_bytes()).hexdigest()==info['audio_sha256']
 assert p['signatures']==score['keys']
 assert [(k[0],k[4],k[2][:-1],k[5])for k in p['keys']]==[(int(m),c,n,why)for j,m,c,n,why in ls(root/'工具/和声分段.csv') if int(j)==i]
 assert all(a<b and text for a,b,text in p['orchestra'])
 rows=[];prompts=[];previous=0;ensemble=[]
 for page in p['staffMusic']:
  m=page['m'];staff=page['staff'];voice=page['voice']
  assert staff in selection[i,m] and (staff>0)==bool(page['notes'])
  a,b=page['a'],page['b']
  assert (page['len'],a,b)==barTimes[i,m] and previous<=a<b
  previous=b
  idx=next(k for k in reversed(p['keys'])if k[0]<=m)
  sig=['C♭','G♭','D♭','A♭','E♭','B♭','F','C','G','D','A','E','B','F♯','C♯'].index(idx[2][:-1])-7
  assert page['fifths']==sig
  phrase,choices=prefs[i,m]
  assert page['phrase']==phrase
  players=page['parts']
  assert len(players)==len({v['staff']for v in players})<=5
  if len(players)>4:assert (i,m) in {(2,1),(2,2),(5,15),(5,74)}
  if i==5 and m in [7,8]:
   assert [q['staff']for q in players]==[3,30,32,33]
   assert players[0]['caption']==page['name']=='双簧管＋单簧管'
   assert players[0]['cues']==[[a,'enter']]
  if i==5 and m in [14,15]:assert staff==6 and page['name']=='低音单簧管'
  assert bool(players)==bool(page['notes'])
  if players:
   assert players[0]['notes']==page['notes']and players[0]['staff']==staff
   counts['合奏小节']+=int(len(players)>1)
   if i==6 and m<=8:
    assert [q['staff'] for q in players]==[25,26,27,28][:m]
    assert sig==2
    if m==4:assert all(v['notes'][-1][:3]==[960,960,'B4']for v in players[2:])
  voices=players[:]
  if players and 'lower'in players[0]:
   lead=players[0];lower=lead['lower']
   assert lower['staff'] in choices and lower['staff'] not in [q['staff']for q in players]
   if i==5 and m in (7,8):assert lower['staff']==4 and lead['doubling']==lower['doubling']==['单簧管']
   assert len(lead['notes'])==len(lower['notes'])
   for hi,lo in zip(lead['notes'],lower['notes']):
    assert hi[:2]==lo[:2] and hi[3]>lo[3] and hi[4:]==lo[4:]
    for line,n in ([(5,hi),(6,lo)] if i==5 and m in (7,8) else []):
     assert tuple(map(str,[i,m,*n[:2],*n[5:],line,1,n[2],n[3],n[4]])) in available
   voices.insert(1,lower)
  for k,player in enumerate(voices):
   s=player['staff'];v=player['voice'];last=0
   assert not k or s in choices
   expected=[]
   for n in player['notes']:
    hit=marks.pop((i,m,s,n[5]),None)
    if hit:
     assert hit[:2]==(n[0],player['name'])
     assert hit[2]!='enter' or not n[4]&1
     expected.append([n[5],hit[2]])
   assert expected==player.get('cues',[])
   for t,h,spelling,midi,tie,start,stop in player['notes']:
    assert a<=start<stop<=b and t>=last-1 and h>0 and t+h<=page['len']+1
    assert tuple(map(str,[i,m,t,h,start,stop,s,v,spelling,midi,tie]))in available
    last=t+h
    ensemble.append([i,m,sig,t,h,start,stop,s,v,player['name'],spelling,midi,tie,'主句'if not k else '合奏','、'.join(player['doubling'])])
  if prompts and prompts[-1][1:]==[a,page['name']]:prompts[-1][1]=b
  else:prompts.append([a,b,page['name']])
  end=0
  for t,h,name,midi,tie,start,stop in page['notes']:
   assert a<=start<stop<=b and h>0 and 0<=t<=page['len']-h+1
   # 七连音取整会相差一个 tick。
   assert t>=end-1 and 0<=tie<=3
   end=t+h
   rows.append([i,m,t,h,start,stop,staff,voice,name,midi,tie])
 assert [list(map(str,r))for r in rows]==[r[:8]+r[9:]for r in melody if int(r[0])==i]
 assert [list(map(str,r))for r in ensemble]==[r for r in reduction if int(r[0])==i]
 counts['缩谱音头']+=len(ensemble)
 assert prompts==p['orchestra']==[[int(a),int(b),label] for k,a,b,label in ls(time/'器乐提示.csv') if int(k)==i]
 counts['五线谱小节']+=sum(bool(v['notes']) for v in p['staffMusic'])
 counts['器乐旋律']+=len(rows)
 assert not any(n['alternative']for n in p['notes'])
 # 校验实际首调与缩谱。MEDAL 从电吉他下行转入 C 蓝调，后段同一动机沿用同一套唱名。
 if i==1:
  for n in p['notes']:
   if n['bar']<=55 or n['bar']>=93:assert n['tonic']=='E♭4'
  def motif(m):
   first=next(line['id']for line in p['phrases']if line['first_bar']==m)
   return [(n['degree'],n['octave'])for n in p['notes']if n['phrase']==first and not(n['tie']&1 and not n['unit'])]
  assert motif(48)==motif(105)
 if i==3:
  def blues(m):return 23<=m<=75 or 100<=m<=190
  assert [(q[0],q[2])for q in p['keys']if q[4]=='C 蓝调']==[(23,'E♭4'),(100,'E♭4')]
  assert p['keys'][0][2]=='C4'
  assert all(b['fifths']==-3 for b in p['staffMusic']+p['backing']if blues(b['m']))
  expected={'C':'6','E♭':'1','F':'2','F♯':'♯2','G♭':'♭3','G':'3','A♭':'4','B♭':'5','B':'♯5'}
  for n in p['notes']:
   assert (n['center']=='C 蓝调')==blues(n['bar'])
   if blues(n['bar'])and n['midi']is not None:
    assert n['tonic']=='E♭4'and n['degree']==expected[n['pitch'][:-1]]
  group=[n for n in p['notes']if n['bar']==73 and 480<=n['tick']<=960]
  assert [(n['unit'],n['duration'],n['end_ms']-n['start_ms'])for n in group]==[(s,240,190)for s in ['じゃ','い','や']]
  assert [(n['unit'],n['midi']) for n in p['notes'] if n['bar']==204][:2]==[('じん',71),('',70)]
 if i==5:assert [n['unit']for n in p['notes']if n['role']=='克洛迪娜' and n['phrase']=='05.29.14']=='ぬ の き れ を や ぶい て や る'.split()
 if i==6:
  def motif(m):return sorted((n["bar"]-m,n["tick"],n["degree"])for n in p["notes"] if m<=n["bar"]<=m+7)
  assert motif(100)==motif(155)
  g=[v for v in p['notes']if v['center']=='G 蓝调']
  assert g and all(109<=n['bar']<=153 and n['tonic']=='B♭3'for n in g)
  assert all(n['degree']=='6' for n in g if n['pitch'].startswith('G'))
  assert [(n['degree'],n['octave'])for n in g if n['phrase']=='06.23.18'and n['unit']]==[('6',0),('7',0),('1',1),('1',1)]
  assert all(page['fifths']==-2 for page in p['staffMusic'] if 109<=page['m']<=153)
 assert set(p['colors'])==set(p['roles'].values())
 for role,color in p['colors'].items():assert [color['base'],color['text']]==palette[role]
 roles={int(s)for s in p['roles']}
 rows={(s,m,t):[h,mid,l,tie] for s,m,t,h,mid,l,v,tie,*_ in score['notes']if s in roles}
 lookup={n['id']:n for n in p['notes']}
 assert len(rows)==len(p['notes'])==len(lookup)
 if i==6:
  for st in (23,24):
   def wordseq(a,b):return [n['unit'] for n in p['notes']if n['staff']==st and a<=n['bar']<=b]
   if st==23:
    assert wordseq(71,74)=='か こ は み ら い み らい は い ま'.split()
    assert wordseq(75,78)=='も や せ も や せ も やし つ くし て'.split()
   assert wordseq(104,105)=='ア タシ は ア タ シ に う ま'.split()
   for m in [193,194,247,248]:
    for n in (n for n in p['notes']if n['staff']==st and n['bar']==m):
     pair=lookup[f"06.{47-st}.{m}.{n['tick']}"]
     assert (n['start_ms'],n['end_ms'])==(pair['start_ms'],pair['end_ms'])
  for m in (51,86):
   for s0,v in [(23,[73,74,72,73]),(24,[66,67,65,66])]:
    assert [n['midi']for n in p['notes']if n['staff']==s0 and m<=n['bar']<=m+1]==v
  assert [(n['unit'],n['midi'])for n in p['notes']if n['staff']==23 and 121<=n['bar']<=122 and n['unit']]==[('つ',67),('な',69),('が',70),('れ',70)]
 if i==2:
  for st in (23,24):assert [n['unit']for n in p['notes']if n['staff']==st and n['bar']==156]==['right','a','way','to','night']
 if i==4:
  assert [(n['unit'],n['midi'])for n in p['notes']if 188<=n['bar']<=189 and n['unit']][-4:]==[('てい',72),('な',67),('い',65),('わ',63)]
 bounds=[(int(a),int(b))for j,m,n,a,b,f in clips if int(j)==i]
 timebars={n['bar']for n in p['notes']}
 assert all(any(int(j)==i and int(m)<=bar<=int(n) for j,m,n,*_ in clips)for bar in timebars)
 ends=defaultdict(int)
 for n in p['notes']:
  key=n['staff'],n['bar'],n['tick']
  h,mid,l,tie=rows[key]
  assert (h,l,tie)==(n['duration'],n['score'],n['tie'])
  if n['midi'] is None:assert i==2 and n['bar']==109 and n['pitch']==None
  else:
   assert mid==n['midi']
   name=n['pitch'];nm='C D EF G A B'.index(name[0])+12*(int(name[-1])+1)+name.count('♯')-name.count('♭')
   tonic_key=next(k for k in reversed(p['keys'])if k[0]<=n['bar'])
   assert n['tonic']==tonic_key[2]
   degree=n['degree']
   assert tonic_key[3]+12*n['octave']+[0,2,4,5,7,9,11][int(degree[-1])-1]+degree.count('♯')-degree.count('♭')==mid
   assert mid==nm and abs(n['hz']-440*2**((mid-69)/12))<.00051
  if i==6:assert old[key][6]==n['pitch'] and old[key][5]==n['role']
  if i==6:assert old[key][7]==n['score']
  a,b=n['start_ms'],n['end_ms']
  if 'tail'in n:assert n['unit'].endswith(n['tail']['unit']) and a<n['tail']['start_ms']<b
  assert ends[key[0]]<=a<b<=1000*info['audio_duration_s']
  ends[key[0]]=b
  assert any(lo<=a<b<=hi for lo,hi in bounds),n
 assert Counter(n for l in p['phrases'] for n in l['notes'])==Counter(lookup.keys())
 # 独立按每对音符的交集回读。
 pairs=set()
 for a in p['notes']:
  if a['midi']==None:continue
  for b in p['notes']:
   if a['staff']>=b['staff']or b['midi']==None:continue
   s=max(a['start_ms'],b['start_ms']);e=min(a['end_ms'],b['end_ms'])
   if s<e:pairs.add((a['id'],b['id'],s,e,abs(b['midi']-a['midi'])))
 assert pairs=={(v['a'],v['b'],v['start_ms'],v['end_ms'],v['semitones'])for v in p['harmony']}
 assert len(pairs)==len(p['harmony'])
 f=next((root/'字幕').glob(f'{i:02}_*.ass'))
 ass=[r.split(',',9)for r in f.read_text(encoding='utf-8-sig').splitlines()if r.startswith('Dialogue: ')]
 styles=[r.split(',')for r in f.read_text(encoding='utf-8-sig').splitlines() if r.startswith('Style: ')]
 for r in styles:
  color=p['colors'][p['roles'][r[0].split('V')[-1]]]['base']
  assert r[3]=='&H00'+color[5:]+color[3:5]+color[1:3] and r[9]=='0'
 assert len(styles)==len(roles)
 assert len(ass)==len(p['phrases'])
 last=defaultdict(int)
 for row,l in zip(ass,p['phrases']):
  a,b=map(ms,row[1:3]);role=row[4];txt=row[-1]
  assert last[role]<=a<b and b==(l['end_ms']+5)//10 and role==l['role']
  last[role]=b
  assert re.sub(r'\{[^}]*\}','',txt)==l['text']
  assert sum(map(int,re.findall(r'\\kf?(\d+)',txt)))==b-a
  t=a;starts=[]
  for typ,x in re.findall(r'\\(kf?)(\d+)',txt):
   if typ=='kf':starts.append(t)
   t+=int(x)
  assert not re.search(r'\{\\kf\d+\}\s',txt),txt
  seq=byline[l['id']]
  assert all(r[4]==r[4].strip() and r[4] and r[9]==palette[role][0] for r in seq)
  assert l['text']==''.join(' '*int(r[8])+r[4] for r in seq)
  expected=[]
  for id0 in l['notes']:
   n=lookup[id0]
   if not n['display']:continue
   expected.append((id0,n['start_ms']))
   if 'tail'in n:expected.append((id0,n['tail']['start_ms']))
  assert expected==[(r[3],int(r[5]))for r in seq]
  assert [int(r[6])for r in seq]==[min(lookup[k]['word_end_ms'],stop)for (k,_),stop in zip(expected,[x[1] for x in expected[1:]]+[l['end_ms']])]
  assert starts==[(x[1]+5)//10 for x in expected]
  assert l['text']==''.join(lookup[n]['display']for n in l['notes'])
 results.append({'曲号':i,'唱段':len(bounds),'人声小节':len(timebars),'字幕行':len(ass),'人声音头':len(lookup),'重唱区间':len(pairs),'不同音高':sum(x[4]>0 for x in pairs)})
 for k,v in results[-1].items():
  if k!='曲号':counts[k]+=v
for k,v in [('人声逐音','人声音头'),('分句','字幕行'),('双人和声','重唱区间')]:
 assert len(ls(time/(k+'.csv')))==counts[v]
assert [counts[k]for k in ['唱段','人声小节','人声音头']]==[62,592,2947]
for k in ['小节','器乐实音','和弦标记','伴奏同时音','首调分句','调号与首调','器乐提示']:counts[k]=len(ls(time/(k+'.csv')))
assert set(byline)=={r[-1]for r in ls(time/'分句.csv')}
counts['提示字组']=len(pieces)
counts['音内短接']=sum(r[7]=='短接' for r in pieces)
counts['角色色']=len(palette)
coords=ls(time/'字幕坐标.csv')
assert len(coords)==sum(r[7]=='起字' for r in pieces)
seen={}
for i in range(1,7):
 rows=[r for r in coords if int(r[0])==i]
 ass=[r.split(',',9) for r in next((root/'字幕').glob(f'同拍_{i:02}_*.ass')).read_text(encoding='utf-8-sig').splitlines() if r.startswith('Dialogue:')]
 assert len(rows)==len(ass)
 for row,v in zip(rows,ass):
  _,line,role,key,t,b,x,y,size,txt=row
  assert role==v[4] and int(x)==seen.setdefault((i,t),int(x))
  assert 48<int(x)<1872 and int(y) in (524,618,712,806,900,994) and 54<=int(size)<=60
  assert re.sub(r'\{[^}]*\}','',v[9])==txt
  assert r'\pos(%s,%s)'%(x,y) in v[9]
  assert ms(v[1])+int(re.search(r'\\k(\d+)',v[9])[1])==(int(t)+5)//10
  assert sum(map(int,re.findall(r'\\kf(\d+)',v[9])))==(int(b)+5)//10-(int(t)+5)//10
assert not marks and not technique and counts['小军鼓音头']==len(drumrows)==704
counts['字幕坐标']=len(coords)
print(json.dumps({'逐曲':results,'统计':dict(counts)},ensure_ascii=False,indent=2))
