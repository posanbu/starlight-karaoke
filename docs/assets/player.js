const $=id=>document.getElementById(id),el=$('audio'),colors=[],inks=[]
// 核听链接只保存曲号与起止毫秒。
const bookmarks={
 sss51:[6,132200,148480],
 sss42:[6,115570,132810],
 sss163:[6,335550,362640],
 sssIntro:[6,0,61638],
 sssEntry:[6,50350,58500],
 sss22:[6,58600,74000],
 j1:[2,0,6400],
 j6:[2,10000,24900],
 m1:[3,0,18000],
 sss86:[6,199430,215770],
 sss121:[6,264110,268500],
 sss67:[6,163630,178880],
 sss71:[6,171260,178880],
 sss77:[6,179030,186940],
 u7:[5,10500,19500],
 u14:[5,33600,42000],
 u74:[5,162300,172650],
 u209:[5,470200,485090],
 sss108:[6,238800,264150],
 sss104:[6,231400,237970],
 sss105:[6,234420,237970],
 sss133:[6,281150,290400],
 sss193:[6,385440,390110],
 sss248:[6,478310,485920],
 j183:[2,387780,416040],
 j186:[2,394020,403020],
 j190:[2,402770,414000],
 j197:[2,418100,434500],
 j69:[2,145020,163410],
 j77:[2,163300,204462],
 j85:[2,182450,185200],
 j110:[2,243150,254730],
 j115:[2,252530,255460],
 j94:[2,204235,223881],
 j133:[2,287550,303040],
 j213:[2,455020,472880],
 j145:[2,310150,319350],
 j156:[2,330780,334050],
 j128:[2,277350,280600],
 p188:[4,438120,442360],
 p145:[4,344280,353240],
 b106:[1,182450,190800],
 m60:[3,97500,101960],
 m136:[3,192650,196730],
 m73:[3,116230,121680],
 m199:[3,285200,291020],
 m204:[3,297160,303610],
 u254:[5,521930,526600],
 m43:[5,88480,92260],
}
let d,tracks,lines,notes,harmonies,high,low,time=0,frame,range=[0,0],sig='',cells=[],live='',jumpId=0,pool,sourceOK=true,keyChanges,partners,early,holdTo,clipbase=0,clipmax=0
const fmt=(t,fine=false)=>{let n=Math.max(0,Math.floor(t/10));return String(Math.floor(n/6000)).padStart(2,'0')+':'+String(Math.floor(n/100)%60).padStart(2,'0')+(fine?'.'+String(n%100).padStart(2,'0'):'')}
function matching(arr,t){return arr.find(n=>n.start_ms<=t&&n.end_ms>t)}
function node(cl,txt){let el=document.createElement('div');el.className=cl;if(txt!=null)el.textContent=txt;return el}
// 调性只由录音时刻决定。换句预告、短休止与切换声部都不改变调性。
// 两人只要还有一条连续唱句，就让对应的短句共用一组时间列。
// 只合并当前画面。索引、字幕和逐音时间仍按原句保存。
let pages,barTick
function pageLines(source){
 let out=source.slice()
 for(const first of source){
  const second=source.find(q=>q.staff===first.staff&&q.start_ms===first.end_ms)
  if(!second)continue
  const other=source.find(q=>q.staff!==first.staff&&q.start_ms>=first.start_ms&&q.start_ms-first.start_ms<=1000&&
   first.end_ms-q.start_ms>=1000&&q.end_ms===second.end_ms)
  if(!other||second.last_bar-first.first_bar>3||!out.includes(first)||!out.includes(second))continue
  const group={...first,notes:[...first.notes,...second.notes],text:first.text+' '+second.text,
   end_ms:second.end_ms,last_bar:second.last_bar,source:[first,second]}
  out=out.map(l=>l===first?group:l).filter(l=>l!==second)
 }
 // 快速交错的对唱：两人各两句，第一句答唱跨过第二句的起点，最后一起收音。
 // 把四句视作同一屏，重叠段不移走仍在唱的字，分句索引仍指原始音头。
 for(let j=0;j+3<out.length;j++){
  const [a,b,c,e]=out.slice(j,j+4)
  if(a.staff===b.staff||a.staff!==c.staff||b.staff!==e.staff||a.end_ms>c.start_ms||b.end_ms>e.start_ms||
     b.start_ms>=a.end_ms||b.end_ms<=c.start_ms||c.end_ms!==e.end_ms||e.end_ms-a.start_ms>7600||
     e.last_bar-a.first_bar>3||[a,b,c,e].some(l=>l.source))continue
  const join=(x,y)=>({...x,notes:[...x.notes,...y.notes],text:x.text+' '+y.text,end_ms:y.end_ms,
   last_bar:y.last_bar,source:[x,y],exchange:true})
  out.splice(j,4,join(a,c),join(b,e))
 }
 return out
}
function spaceBeats(slots){
 // 采用谱面音头间隔，变速或抢拍不会改变字距。空白单独占列，不参与歌词扫色。
 const intervals=slots.slice(1).map((s,i)=>s.tick-slots[i].tick)
 const positive=intervals.filter(n=>n>=80).sort((a,b)=>a-b)
 const step=Math.min(480,positive[Math.floor(positive.length*.12)]||240)
 const pitch=prefs.numbers?1.43:1.15
 for(let j=1;j<slots.length;j++){
  const slot=slots[j],distance=intervals[j-1]
  const units=distance>0?Math.min(2.18,distance/step):1
  const occupied=(slots[j-1].w+slot.w)/2
  slot.space=Math.max(slot.break ? .10 : 0,units*pitch-occupied,0)
 }
}
function lyricBlocks(timeline,limit){
 const blocks=[]
 let rest=timeline.slice()
 while(rest.length){
  rest[0].space=0
  let n=0,total=0
  for(const slot of rest){
   if(n&&total+slot.w+slot.space>limit)break
   total+=slot.w+slot.space;n++
  }
  if(n<rest.length){
   const possible=rest.slice(0,n+1).map((s,i)=>i&&s.bar!==rest[i-1].bar?i:0)
    .filter(i=>i>=n*.52&&rest.length-i>=2)
   if(possible.length)n=possible.at(-1)
   else if(n>=4&&rest.length-n===1)n--
  }
  blocks.push(rest.splice(0,n))
 }
 return blocks
}

// 参照音按无点 1 的实际八度计算。保留音名拼写，区分增四度和减五度。
const stageName={华恋:'華恋',光:'ひかり',真昼:'まひる',纯那:'純那',奈奈:'なな',真矢:'真矢',克洛迪娜:'クロ',双叶:'双葉',香子:'香子'}
const keyModes={大调:'maj',小调:'min',蓝调:'blues',中心:'center',色彩:'color'}
function keyName(key){
 const [tonic,mode]=key[4].split(' ')
 return tonic+' '+keyModes[mode]
}
function intervalName(h){
 if(!h.semitones)return '同度'
 const type={纯:'完全',大:'長',小:'短',减:'減',增:'増'}[h.interval[0]]
 return type+(' 一二三四五六七八九十'.indexOf(h.interval[1]))+'度'
}
const majorSteps=[0,2,4,5,7,9,11]
const letterStep=p=>7*Number(p.at(-1))+'CDEFGAB'.indexOf(p[0])
function oldDegree(key,pitch,midi){
 const steps=letterStep(pitch)-letterStep(key[2]),octave=Math.floor(steps/7)
 const j=steps-octave*7,delta=midi-key[3]-12*octave-majorSteps[j]
 return {degree:(delta<0?'♭':'♯').repeat(Math.abs(delta))+(j+1),octave}
}
function directedInterval(from,a,to,b){
 if(a===b)return 'P1'
 const steps=Math.abs(letterStep(to)-letterStep(from)),j=steps%7
 const dev=Math.abs(b-a)-Math.floor(steps/7)*12-majorSteps[j]
 const type=([0,3,4].includes(j)?{0:'P',1:'A','-1':'d'}:{0:'M',1:'A','-1':'m','-2':'d'})[dev]
 return (b>a?'↑':'↓')+(type||'')+(steps+1)
}
function degreeLabel(n){
 return n.degree+(n.octave>0?'↑':'↓').repeat(Math.abs(n.octave))
}
function degreeNode(n){
 const num=document.createElement('span')
 num.className='pivotNote';num.textContent=n.degree
 if(n.octave){
  num.classList.add(n.octave>0?'up':'dn')
  num.dataset.dots='•'.repeat(Math.abs(n.octave))
 }
 return num
}
// 在整曲时间线上先定调性，再决定唱词是否需要接唱提示。器乐按校时后的起拍，人声若抢在起拍前则随首音。
const pivots=new WeakMap()
function planPivots(){
 keyChanges=d.keys.map((q,i)=>{
  if(!i)return [0,q]
  const bar=d.bars.find(r=>r[0]>=q[0])
  const beat=barTime(q[0])??bar?.[1]??d.duration_ms
  const onset=Math.min(...d.notes.filter(n=>n.bar===q[0]&&n.midi!=null).map(n=>n.start_ms))
  return [Math.min(beat,onset),q]
 })
 for(let i=1;i<keyChanges.length;i++){
  const entry=keyChanges[i],[at,q]=entry,old=keyChanges[i-1][1]
  const kept=q[3]===old[3]
  const reference=oldDegree(old,q[2],q[3])
  const step=directedInterval(old[2],old[3],q[2],q[3])
  const next=keyChanges[i+1]?.[0]??d.duration_ms
  const measure=d.bars.find(r=>r[0]===q[0])
  const length=measure?measure[2]-measure[1]:2400
  // 同一小节内、距换调至多 1.5 秒的一次起唱。另一位的迟答不重报。
  const starts=tracks.map(tr=>{
   const idx=tr.ev.findIndex(n=>n.bar>=q[0]&&n.midi!=null&&!continued(n))
   return {n:tr.ev[idx],before:tr.ev[idx-1]}
  }).filter(({n})=>n&&n.start_ms<next)
  const first=Math.min(...starts.map(({n})=>n.start_ms))
  const handoff=starts.filter(({n})=>n.bar===q[0]&&n.start_ms-at<=1500&&n.start_ms-first<=500)
  const instrumental=!handoff.length
  const until=Math.min(next,at+Math.max(3800,Math.min(4800,length*2)),instrumental?first:Infinity)
  const formula='New 1 = Old '+degreeLabel(reference)
  const keys=keyName(old)+' → '+keyName(q)
  const detail=keys+'    '+formula+(kept?'':'    '+step)+'    1 = '+old[2]+' → '+q[2]
  entry.cue={formula,keys,step,kept,until,instrumental,from:old[2],to:q[2],detail}
  if(kept)continue
  for(const {n,before}of handoff){
   const oldNote=oldDegree(old,n.pitch,n.midi)
   const jump=before?.midi!=null&&before.tonic===old[2]&&n.start_ms-before.end_ms<=Math.min(3200,length*1.5)?
    directedInterval(before.pitch,before.midi,n.pitch,n.midi):''
   const detail=(jump?before.pitch+' → '+n.pitch+'　'+jump+'　':n.pitch+'　')+
    'Old '+degreeLabel(oldNote)+' (1 = '+old[2]+') → New '+degreeLabel(n)+' (1 = '+q[2]+')'
   pivots.set(n,{oldNote,jump,detail,cue:entry.cue})
  }
 }
}
function showPivot(entry,t,changed){
 const el=$('pivot'),cue=prefs.changes&&t<entry.cue?.until?entry.cue:null
 if(changed||el.cue!==cue){
  // 预告整句时先排好位置。只在对应的换调窗口点亮，跳播、回放也按同一时钟。
  for(const v of cells)if(v.pivot){
   const on=v.pivot.cue===cue
   v.elem.classList.toggle('keyChange',on)
   v.hint.style.visibility=on?'visible':'hidden'
  }
 }
 if(el.cue===cue)return
 el.cue=cue;el.replaceChildren();el.hidden=!cue
 if(!cue)return
 el.title=cue.detail
 el.classList.toggle('instrumental',cue.instrumental)
 if(cue.instrumental&&!cue.kept)el.append(node('origins',cue.from+' → '+cue.to))
 el.append(node('ref',cue.formula))
 if(!cue.kept)el.append(node('shift',cue.step))
}
function pivotHint(n){
 const {oldNote,jump,detail}=pivots.get(n)
 const hint=node('pivotHint')
 hint.title=detail;hint.setAttribute('aria-label',detail)
 const previous=node('oldDegree','Old '),current=node('newDegree','New ')
 previous.append(degreeNode(oldNote));current.append(degreeNode(n))
 hint.append(previous,node('arrow','→'),current)
 if(jump)hint.append(node('shift',jump))
 return hint
}
// 每个入唱点只记原轨中能确认的一个参照音。时间在录音轴上，单位 ms。
// 无稳定音高或录音中没有前奏时只给首唱音。不得将鼓声、刮奏或静默配成和弦。
const leadIns={
 1:{48:[71300,'C3'],75:[118090,'F3'],105:[181100,'C4'],128:[220380,'A♭2']},
 2:{44:[95262,'F4'],77:[161858,'E♭3'],101:[221622],120:[262006,'B♭3'],133:[286905,'B♭3'],
    161:[341150,'C♭3'],204:[433734,'B♭2'],221:[471770,'G3']},
 3:{60:[96830],118:[163350],140:[198670,'B♭2'],144:[205030,'B♭2'],148:[211470,'B♭2'],
    152:[217830,'B♭2'],156:[224070,'B♭2'],160:[230320,'B♭2'],191:[269060],214:[321240],
    262:[377295,'F4',380195,'D♭3']},
 4:{54:[128870,'A4'],137:[325980],186:[432788,'D3'],236:[549066,'D4']},
 5:{31:[69100,'E♭4'],42:[86455,'D4'],93:[216380],126:[263430],175:[410140,'G2'],246:[515190,'F♯4'],286:[559260,'A4']},
 6:{22:[61387,'F♯3',62030,'G4'],51:[130930,'F♯4'],67:[162050,'E4'],86:[198170],
    99:[223031,'F4'],139:[292470],154:[318450,'G2',320130,'G4'],179:[362063,'G4'],
    223:[436150,'G2'],247:[477432,'B4']}
}
let modulations=[],entrances=[],bridge=null
function planCues(){
 const pitched=d.notes.filter(n=>n.midi!=null&&!continued(n)).sort((a,b)=>a.start_ms-b.start_ms)
 const byTime=t=>keyChanges.findLast(([at])=>at<=t)
 entrances=[]
 for(const [bar,[start,anchor,second,reply]] of Object.entries(leadIns[d.id])){
  const n=pitched.find(p=>p.bar===+bar&&p.start_ms>start)
  if(!n)continue
  const at=n.start_ms,voices=pitched.filter(p=>p.start_ms===at)
  const entry=byTime(at),previous=keyChanges[keyChanges.indexOf(entry)-1]
  const pivot=previous&&entry[0]>=start-1700&&entry[1][3]!==previous[1][3]?entry:null
  entrances.push({start,at,voices,anchor,second,reply,pivot,key:entry[1],old:pivot?previous[1]:null})
 }
 modulations=[]
 for(const [i,entry] of keyChanges.entries()){
  if(!i)continue
  const [at,key]=entry,old=keyChanges[i-1][1]
  if(key[3]===old[3])continue
  const first=pitched.find(n=>n.start_ms>=at),last=pitched.findLast(n=>n.start_ms<at)
  const bar=d.bars.find(b=>b[0]===key[0]-1),next=keyChanges[i+1]?.[0]??Infinity
  const input=entrances.find(v=>v.pivot===entry)
  const end=last?(singEnd.get(last)??last.end_ms):0
  const direct=!input&&first&&first.start_ms<Math.min(at+2500,next)&&end>=at-3000
  // 连唱从上一小节提示，过慢时限长。密集处为前一个切换留出确认时间。
  const preparation=input&&input.start<at?input.start:Math.max(at-3100,bar?.[1]??at-1600)
  let from=Math.max(keyChanges[i-1][0]+500,preparation)
  let until=Math.min(next,input?input.at+1650:Math.max(at+1900,(direct?first.start_ms:at)+1160))
  if(direct){
   const linked=pages.find(l=>l.start_ms<=from&&l.end_ms>=until)
   if(linked&&from-linked.start_ms<500)from=linked.start_ms
   if(linked&&linked.end_ms-until<1550)until=Math.min(next,linked.end_ms)
  }
  const q={at,key,old,from,until,direct,input,entry}
  if(direct){
   // 直接跨句时也保留切换两侧的音。每个时间点仍只有原来的一个音符节点。
   q.parts=tracks.map((tr,k)=>{
    const ev=tr.ev.filter(n=>!continued(n)&&(singEnd.get(n)??n.end_ms)>from&&n.start_ms<until)
    if(!ev.length)return null
    const section=tr.ln.find(l=>l.start_ms<=from&&l.end_ms>=until)
    const fragment=section||{id:'bridge'+i+'-'+k,staff:tr.staff,role:tr.name,first_bar:ev[0].bar,
     notes:ev.map(n=>n.id),start_ms:ev[0].start_ms,end_ms:singEnd.get(ev.at(-1))??ev.at(-1).end_ms}
    return {l:fragment,k,name:tr.name}
   }).filter(Boolean)
  }
  modulations.push(q)
 }
 for(let j=1;j<modulations.length;j++)modulations[j-1].until=Math.min(modulations[j-1].until,modulations[j].from)
}
function guideAt(t){
 if(!prefs.numbers||!prefs.changes)return null
 const lead=entrances.find(a=>t>=a.start&&t<a.at)
 const change=modulations.find(q=>q.from<=t&&t<q.until&&(q.direct||q.input))
 return lead||change?{lead,change}:null
}
function midiOf(p){
 return 12*(1+Number(p.at(-1)))+[0,2,4,5,7,9,11]['CDEFGAB'.indexOf(p[0])]+Number(p.includes('♯'))-Number(p.includes('♭'))
}
// 此行属于首调谱，与曲线、音名读数、右上角当前调号的开关独立。
function bridgeHeader(info,t){
 const {lead,change:q}=info,header=node('bridge')
 const flipped=q&&t>=q.at
 if(q?.input?.anchor)header.classList.add('withReference')
 if(q){
  const keyNameShort=key=>keyName(key).replace(' min','m').replace(' maj','').replace(' center','')
  const key=keyNameShort(q.key)
  const label=node('nextKey',(flipped?'✓ New ':'Next ')+key+' · 1='+q.key[2])
  label.dataset.key=key+' · 1='+q.key[2]
  header.append(label)
 }
 if(lead){
  const ref=t>=lead.second?lead.reply:lead.anchor
  if(ref){
   const degree=k=>oldDegree(k,ref,midiOf(ref)).degree
   const relation=lead.old?'Old '+degree(lead.old)+' → New '+degree(lead.key):degree(lead.key)
   const mark=node('reference',ref+' = '+relation)
   mark.title='Reference · '+ref+' · '+fmt(t>=lead.second?lead.second:lead.start,true)
   header.append(mark)
  }
  const voices=node('singIn',ref?'→  In ':'In  ')
  for(const [j,n] of lead.voices.entries()){
   if(j)voices.append(' / ')
   const part=node('startPitch',n.pitch+' = '+n.degree)
   part.style.color=d.colors[n.role].text;part.title=stageName[n.role]+' · '+fmt(n.start_ms,true)
   voices.append(part)
  }
  header.append(voices)
 }
 return header
}
function degreePair(n,q){
 const pair=node('degreePair')
 const a=oldDegree(q.old,n.pitch,n.midi),b=oldDegree(q.key,n.pitch,n.midi)
 const old=degreeNode(a),fresh=degreeNode(b)
 old.classList.add('prior');fresh.classList.add('incoming')
 pair.append(old,fresh)
 pair.dataset.pitch=n.pitch
 pair.title=n.pitch+' · Old '+degreeLabel(a)+' / New '+degreeLabel(b)
 pair.setAttribute('aria-label',pair.title)
 return pair
}
function rowKeys(q){
 const tags=node('rowKeys')
 tags.append(node('prior','Old '+q.old[2].slice(0,-1)),node('incoming','New '+q.key[2].slice(0,-1)))
 return tags
}
// 同列两个固定锚点。只切换跨界长音、各声部首个新音与随后唱到的音。
// 每个节点的交接时刻在排版时算好，回拖可直接还原，音头之间不触发布局。
function exchange(q,t){
 const box=$('lyrics'),now=t>=q.at
 if(box.classList.contains('switched')!==now){
  box.classList.toggle('switched',now)
  const status=box.querySelector('.nextKey')
  if(status)status.firstChild.data=(now?'✓ New ':'Next ')+status.dataset.key
 }
 for(const v of cells){
  if(v.switchAt==null)continue
  const useNew=t>=v.switchAt
  if(useNew!==v.useNew){
   v.elem.classList.toggle('newMain',useNew)
   v.useNew=useNew
  }
 }
}

function planSong(){
 planTies()
 // 两人先后进入同一组时，一开始就留好上下行，避免唱到一半重排。
 const overlaps=new Map(pages.map(l=>[l,pages.filter(r=>l.staff!==r.staff&&r.start_ms<l.end_ms&&l.start_ms<r.end_ms)]))
 partners=new Map();early=new Map();holdTo=new Map()
 for(const l of pages){
  const other=overlaps.get(l)
  if(other.length===1&&overlaps.get(other[0]).length===1&&
     Math.min(other[0].end_ms,l.end_ms)-Math.max(other[0].start_ms,l.start_ms)>=400)partners.set(l,other[0])
  early.set(l,l.start_ms-1200)
  holdTo.set(l,l.end_ms)
 }
 // 不足一秒的换气直接接下一句。间奏两端只剩半秒左右的残拍时，在小节线上切画面。
 let end=0
 for(const l of pages){
  const at=early.get(l)
  if(at>end){
   const first=d.bars.find(r=>r[1]<=end&&end<r[2])
   const last=d.bars.find(r=>r[1]<at&&at<=r[2])
   const showFrom=first&&first[2]-end<600?first[2]:end
   const showUntil=last&&at-last[1]<600?last[1]:at
   if(showUntil-showFrom<950){
    if(at-end<1000)early.set(l,end)
   }else{
    if(showFrom>end)for(const q of pages)if(q.end_ms===end)holdTo.set(q,showFrom)
    early.set(l,showUntil)
   }
   for(const q of pages)if(l.start_ms===q.start_ms)early.set(q,early.get(l))
  }
  end=Math.max(end,l.end_ms)
 }
 // 交替对唱时，另一人的短空隙不用把还在唱的那一行移回中间。
 for(const tr of tracks)for(const [i,l] of tr.ln.entries()){
  const prev=tr.ln[i-1],from=early.get(l)
  if(prev&&from>prev.end_ms&&from-prev.end_ms<600&&
     overlaps.get(l).some(q=>q.start_ms<prev.end_ms))early.set(l,prev.end_ms)
  if(overlaps.get(l).length>1){
   const last=overlaps.get(l).at(-1)
   const until=Math.min(last.end_ms,early.get(tr.ln[i+1])??Infinity)
   if(last.start_ms>l.end_ms-600&&until>l.end_ms)holdTo.set(l,until)
  }
 }
}
// 折行过多时整组等比收进固定画面，保留两条声部的共同时间列。
function fitScene(){
 const scene=$('viewport'),box=$('lyrics'),chart=$('pitch')
 const height=scene.clientHeight-(chart.hidden?0:chart.offsetHeight)-4
 const scale=Math.min(1,height/Math.max(1,box.offsetHeight))
 box.style.marginBlock=scale<1?(height-box.offsetHeight)/2+'px':''
 box.style.transform=scale<1?'scale('+scale+')':''
}
// 只保存一套显示偏好。file:// 禁用存储时，本次打开期间仍可换曲沿用。
const defaults={lyrics:true,numbers:true,next:true,key:true,staff:true,backing:true,curve:true,degrees:true,names:true,intervals:true,changes:true}
const prefKey='seisho.player.layers.v1',prefs={...defaults}
const controls=[...$('options').querySelectorAll('input')]
const primary=['lyrics','numbers','staff','curve','names','intervals']
try{
 const stored=JSON.parse(localStorage.getItem(prefKey))
 for(const key in defaults)if(typeof stored?.[key]==='boolean')prefs[key]=stored[key]
 if(!primary.some(k=>prefs[k]))Object.assign(prefs,defaults)
}catch{}
const vocalText=()=>prefs.lyrics||prefs.numbers
const panelShown=()=>prefs.curve||prefs.names||prefs.intervals
function viewLayout(){
 const stage=$('viewport').parentElement,chart=$('pitch')
 const staffOnly=prefs.staff&&!vocalText(),readout=prefs.names||prefs.intervals
 pitchPlan=null
 const active=primary.filter(k=>prefs[k])
 for(const input of controls){
  const k=input.name
  input.checked=prefs[k]
  input.disabled=k==='degrees'&&!prefs.curve||k==='next'&&!prefs.lyrics||
   k==='backing'&&(!prefs.staff||!vocalText())||active.length===1&&k===active[0]
 }
 stage.classList.toggle('interval',panelShown())
 stage.classList.toggle('combined',prefs.curve&&prefs.numbers&&prefs.lyrics)
 stage.classList.toggle('scoreOnly',staffOnly)
 stage.classList.toggle('graphOnly',!prefs.staff&&!vocalText())
 stage.classList.toggle('noWords',!prefs.lyrics)
 stage.classList.toggle('noStaff',!prefs.staff)
 chart.hidden=!panelShown()
 chart.classList.toggle('noCurve',!prefs.curve)
 chart.classList.toggle('noReadout',!readout)
 $('roll').hidden=!prefs.curve
 $('relation').hidden=!readout
 $('relation').classList.toggle('noInterval',!prefs.intervals)
 const available=$('viewport').clientHeight-chart.offsetHeight-46
 stage.style.setProperty('--available-score',Math.max(40,Math.min(276,available))+'px')
}
function applyPreferences(values,save=false){
 Object.assign(prefs,values)
 if(save)try{localStorage.setItem(prefKey,JSON.stringify(prefs))}catch{}
 viewLayout()
 sig='';live='';hidePeek()
 if(d){preparePaper();show(time)}
}
$('options').onchange=e=>applyPreferences({[e.target.name]:e.target.checked},true)
$('defaults').onclick=()=>applyPreferences(defaults,true)
// 在整曲坐标里排一次标签。相邻音与两条线一起避让，随曲线平移，不随播放帧跳位。
let pitchPlan
function pitchLabels(w,h,span){
 if(pitchPlan?.song===d&&pitchPlan.w===w&&pitchPlan.h===h)return pitchPlan
 const size=h<75?9:w<530?10.5:12,unit=w/span
 const guide=(prefs.changes||prefs.degrees)?Math.ceil(size*1.55):0
 const top=guide+Math.min((h-guide)*.25,size*1.49),bottom=Math.min((h-guide)*.23,size*1.48)
 const y=m=>top+(high-m)*(h-top-bottom)/Math.max(1,high-low)
 // 上下两处共用同一组新旧调换算。按谱面宽度固定内容，变音浮现时不挤压文字。
 const guideWidth=w-7-(prefs.degrees?size*6:0)
 const changes=keyChanges.slice(1).map(entry=>{
  const {keys,formula,step,kept,until,detail}=entry.cue
  const compact=guideWidth<245?keys.replaceAll(' min','m').replaceAll(' maj','').replaceAll(' center','').replaceAll(' color',''):keys
  const label=guideWidth>=390?detail:compact+'   '+formula+(kept?'':'   '+step)
  const cue=modulations.find(q=>q.entry===entry)
  return {at:entry[0],label,until,from:cue?.from??entry[0]-1600,old:cue?.old,key:entry[1]}
 })
 const altered=tracks.map(()=>[])
 const candidates=[],all=[],labels=[]
 tracks.forEach((tr,k)=>{
  for(const n of tr.ev){
   if(n.midi==null||continued(n))continue
   const end=singEnd.get(n)??n.end_ms
   const x=n.start_ms*unit,right=end*unit,cy=y(n.midi)
   const accidental=/[♯♭♮]/.test(n.degree)
   const a={n,k,x,right,cy,start:n.start_ms,end,accidental,priority:pivots.has(n)?4:accidental?3:!n.tick?2:1}
   if(accidental)altered[k].push(a)
   all.push(a)
   const same=candidates.find(q=>q.start===a.start&&q.cy===cy&&q.n.degree===n.degree)
   if(!same)candidates.push(a)
   else {same.shared=true;same.priority=Math.max(a.priority,same.priority)}
  }
 })
 candidates.sort((a,b)=>b.priority-a.priority||a.start-b.start)
 for(const c of candidates){
  const {n,cy,k,shared}=c
  const half=.5*size*(n.degree.length>1?1.45:.86)+1
  const center=(c.x+Math.min(c.right,c.x+size*2.5))/2
  const left=center-half,right=center+half
  const near=all.filter(p=>p.x<right+1&&p.right>left-1)
  const direction=near.some(p=>p.cy<cy)?1:-1
  const offset=size*.6+3
  for(const dy of [direction,-direction]){
   const row=cy+dy*offset
   if(row<guide+size*.76||row>h-size*.76)continue
   if(near.some(p=>Math.abs(row-p.cy)<offset-.1))continue
   if(labels.some(l=>l.left<right&&l.right>left&&Math.abs(l.row-row)<size*1.36))continue
   labels.push({...c,left,right,center:center/unit,row})
   break
  }
 }
 return pitchPlan={song:d,w,h,y,size,changes,labels,guide,guideWidth,altered}
}
// 变音提示按声部保留至收音后 1.6 秒。转调时清掉旧调的变音，跳播不带入上个位置的提示。
function pitchGuide(plan,t){
 const entry=plan.changes.findLast(c=>c.at<=t)
 const change=prefs.changes&&plan.changes.findLast(c=>t>=c.from&&t<c.until)
 const held=prefs.degrees?plan.altered.map(events=>{
  const a=events.findLast(n=>n.start<=t)
  return a&&a.start>=(entry?.at??0)&&t<a.end+1600?a:null
 }):[]
 return {change,held}
}
function drawLabels(ctx,plan,t,x,w,h){
 const {size,changes,labels,guide}=plan
 const {change,held}=pitchGuide(plan,t)
 ctx.save()
 ctx.textBaseline='middle'
 if(prefs.changes)for(const q of changes){
  const a=x(q.at)
  if(a<0||a>w)continue
  ctx.fillStyle=ctx.strokeStyle='#ffdb94'
  ctx.lineWidth=1.5;ctx.globalAlpha=.92;ctx.setLineDash([4,3])
  ctx.beginPath();ctx.moveTo(a,guide+3);ctx.lineTo(a,h-2);ctx.stroke()
  ctx.beginPath();ctx.moveTo(a-4,guide);ctx.lineTo(a+4,guide);ctx.lineTo(a,guide+5);ctx.fill()
 }
 if(change){
  ctx.textAlign='left';ctx.font='650 '+(size+1)+'px system-ui,sans-serif'
  ctx.globalAlpha=(t<change.at?.74:1)*smooth((change.until-t)/360)*(.72+.28*smooth((t-change.from)/160))
  ctx.fillStyle='#ffdb94'
  const split=x(change.at),room=Math.min(split,plan.guideWidth-split)
  if(change.old&&room>size*5.5){
   ctx.textAlign='right';ctx.fillText('Old 1='+change.old[2],split-6,guide/2)
   ctx.textAlign='left';ctx.fillText('New 1='+change.key[2],split+6,guide/2)
   ctx.fillRect(split,2,1,guide-2)
  }else ctx.fillText(change.label,2,guide/2,plan.guideWidth)
 }
 ctx.font='700 '+(size+1)+'px system-ui,sans-serif'
 ctx.textAlign='right'
 held.forEach((a,k)=>{
  if(!a)return
  ctx.globalAlpha=1-.44*smooth((t-a.end)/550)-.56*smooth((t-a.end-1200)/400)
  ctx.fillStyle=inks[k]
  ctx.fillText(degreeLabel(a.n),w-2-(held.length-1-k)*size*2.9,guide/2)
 })
 ctx.font='600 '+size+'px system-ui,sans-serif'
 ctx.textAlign='center'
 if(prefs.degrees)for(const l of labels){
  const a=x(l.center)
  if(a< -size||a>w+size)continue
  ctx.fillStyle=l.shared?'#ecf6f8':inks[l.k]
  ctx.globalAlpha=t<l.start?.78:t<l.end?1:1-.47*smooth((t-l.end)/(l.accidental?1550:420))
  ctx.fillText(l.n.degree,a,l.row)
  const octave=l.n.octave
  for(let j=0;j<Math.abs(octave);j++){
   ctx.beginPath();ctx.arc(a,l.row-Math.sign(octave)*(.55*size+2*j),.92,0,2*Math.PI);ctx.fill()
  }
 }
 ctx.restore()
}

function draw(t){
 const c=$('roll'),w=c.clientWidth,h=c.clientHeight,ratio=window.devicePixelRatio||1
 if(!w)return
 if(c.width!==Math.round(w*ratio)||c.height!==Math.round(h*ratio)){c.width=Math.round(w*ratio);c.height=Math.round(h*ratio)}
 const ctx=c.getContext('2d');ctx.setTransform(ratio,0,0,ratio,0,0);ctx.clearRect(0,0,w,h)
 const span=w<550?4100:6750,L=t-span*.31,x=u=>w*(u-L)/span
 const plan=pitchLabels(w,h,span),y=plan.y
 ctx.lineWidth=1
 for(let p=low;p<=high;p++){if(p%3)continue;ctx.fillStyle='#c0dfef15';ctx.fillRect(0,y(p),w,1)}
 tracks.forEach((tr,k)=>{
  const col=colors[k];ctx.strokeStyle=col;ctx.lineCap='round'
  let last=null
  for(let n of tr.ev){
   if(n.end_ms<L||n.start_ms>L+span||n.midi===null)continue
   let a=x(n.start_ms),b=x(n.end_ms),v=y(n.midi)
   if(last&&last.end_ms===n.start_ms&&last.midi!==n.midi&&n.display&&!/^\s/.test(n.display)){
    ctx.globalAlpha=.42;ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(a-1,y(last.midi));ctx.lineTo(a+1,v);ctx.stroke()
   }
   const tied=tiedSpan.get(n)
   const start=tied&&tied.start<n.start_ms?a:a+(/^\s/.test(n.display)?5.5:1.8)
   const end=tied&&tied.stop>n.end_ms?b:b-1.8
   const since=t-(tied?.stop??n.end_ms)
   ctx.globalAlpha=since>0?1-.58*smooth(since/520):1;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(start,v);ctx.lineTo(Math.max(start,end),v);ctx.stroke()
   last=n
  }
 })
 ctx.globalAlpha=1
 // 同音沿同一条水平线分两色，音中心不变。
 const unified=(v)=>{let g=ctx.createLinearGradient(0,v-3,0,v+3)
  g.addColorStop(0,inks[0]);g.addColorStop(.5,inks[0]);g.addColorStop(.5,inks[1]);g.addColorStop(1,inks[1]);return g}
 for(let q of harmonies){
  if(q.semitones||q.end_ms<L||q.start_ms>L+span)continue
  let v=y(notes[q.a].midi),start=x(q.start_ms)+([q.a,q.b].some(id=>/^\s/.test(notes[id].display))?5.5:1.8)
  ctx.globalAlpha=1-.58*smooth((t-q.end_ms)/520);ctx.strokeStyle=unified(v);ctx.lineWidth=5
  ctx.beginPath();ctx.moveTo(start,v);ctx.lineTo(Math.max(start,x(q.end_ms)-1.8),v);ctx.stroke()
 }
 drawLabels(ctx,plan,t,x,w,h)
 ctx.globalAlpha=1;ctx.fillStyle='#fff9';ctx.fillRect(x(t),plan.guide+2,1.25,h-plan.guide-5)
 const same=matching(harmonies,t)?.semitones===0
 tracks.forEach((tr,k)=>{const n=matching(tr.ev,t);if(!n||n.midi===null||(k&&same))return
 ctx.fillStyle=same?unified(y(n.midi)):inks[k];ctx.strokeStyle='#182939';ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(x(t),y(n.midi),5.6,0,2*Math.PI);ctx.fill();ctx.stroke()})
}

function singer(name){
 const e=document.createElement('span');e.className='singer';e.textContent=stageName[name];e.style.color=d.colors[name].text;return e
}
function namesFor(l){return pages.filter(q=>q.start_ms===l.start_ms&&q.text===l.text).map(q=>singer(q.role))}
function roleLabel(name,k){
 const [who,part]=name.split(' · '),tag=node('role',stageName[who])
 if(part)tag.append(node('part',part))
 tag.style.setProperty('--c',inks[k]);return tag
}
function noteCell(n,last){
 const t=node('cell'+(last&&last.bar!==n.bar?' boundary':''))
 let num=node('number',n.degree||'×')
 if(n.octave){num.classList.add(n.octave>0?'up':'dn');num.dataset.dots='•'.repeat(Math.abs(n.octave))}
 const label=n.display,word=node('kana',label.trim())
 if(/^\s/.test(label))t.classList.add('gap')
 if(!label)t.classList.add('held')
 if(n.tail){
  const tail=document.createElement('span'),head=document.createElement('span')
  head.className='head';head.textContent=label.trim().slice(0,-n.tail.unit.length)
  tail.className='tail';tail.textContent=n.tail.unit;word.replaceChildren(head,tail)
  t.title='連音 '+n.tail.unit+' · '+fmt(n.tail.start_ms,true)+'　'
 }
 t.append(num,word);t.title+=stageName[n.role]+'　'+(n.pitch||'Breath')+'　'+fmt(n.start_ms,true)
 if(pivots.has(n))t.title+='　'+pivots.get(n).detail
 t.onclick=()=>{if(n.start_ms<range[0]||n.start_ms>=range[1])$('loop').checked=false;jump(Math.max(0,n.start_ms-50));if(el.paused)play()}
 return t
}
function paint(visible,t){
 const box=$('lyrics');box.replaceChildren();box.classList.remove('compact');cells=[];box.style.transform='';box.style.marginBlock=''
 const q=bridge?.change
 box.classList.toggle('dual',!!q)
 box.classList.toggle('switched',!!q&&t>=q.at)
 if(!visible.length){
  let r=node('interlude')
  const ensemble=node('ensemble');ensemble.id='ensemble';r.append(ensemble)
  if(bridge){r.classList.add('preparing');r.append(bridgeHeader(bridge,t))}
  if(prefs.staff){const sheet=node('staff');sheet.id='staff-slot';r.append(sheet)}
  box.append(r);return
 }
 if(bridge)box.append(bridgeHeader(bridge,t))
 const duet=visible.length===2
 if(d.id===6 && duet && visible.some(v=>[117,119,121,139,143,154,156,159,223,227,231,235,247,251,255].includes(v.l.first_bar)))visible.sort((a,b)=>b.k-a.k)
 const each=v=>v.l.notes.map(id=>notes[id]).filter(n=>prefs.numbers?!continued(n):n.display)
 // 两条轨共用时刻列。窄屏把两行一起折到下一组，唱词只占自己发音的位置。
 const marks=new Map(),colWidth=n=>{
  const label=n.display.trim()
  const digits=q&&n.midi!=null?Math.max(...[q.key,q.old].map(k=>oldDegree(k,n.pitch,n.midi).degree.length)):n.degree?.length
  const w=Array.from(prefs.lyrics?label:'').reduce((a,c)=>a+(c.charCodeAt(0)<128?.68:1.03),0)
  return Math.max(prefs.numbers?(digits>2?2.05:digits>1?1.48:1.24):1.04,w+(prefs.numbers?.12:.06))
 }
 for(const v of visible)for(const n of each(v)){
  let slot=marks.get(n.start_ms)||{at:n.start_ms,w:0,min:0,space:0,tick:barTick[n.bar]+n.tick,bar:n.bar}
  slot.w=Math.max(slot.w,colWidth(n))
  slot.min=Math.max(slot.min,colWidth(n)-(prefs.numbers?.14:0))
  if(/^\s/.test(n.display))slot.break=true
  marks.set(slot.at,slot)
 }
 const firstNew=new Map()
 if(q)for(const v of visible){
  const n=each(v).find(n=>n.midi!=null&&n.start_ms>=q.at)
  if(n)firstNew.set(v.l,n.start_ms)
 }
 const timeline=[...marks.values()].sort((a,b)=>a.at-b.at)
 // 每个屏宽和模式使用固定字号。先收紧空白，再按小节折行，最后才适配超长组。
 const side=parseFloat(getComputedStyle(box).getPropertyValue('--side'))
 const width=box.clientWidth-6-side
 const height=$('viewport').clientHeight-$('pitch').offsetHeight
 const cap=prefs.numbers&&prefs.lyrics?Math.floor((height-32)/11.8):Math.floor((height-36)/5.5)
 const size=Math.min(prefs.numbers?22:panelShown()?19:28,Math.max(12,Math.min(cap,Math.round((width+side)*(prefs.numbers?.045:panelShown()?.048:.053)))))
 // 简谱与曲线并看时，以四行的最大占高统一算间距，换句不挪动曲线。
 box.style.setProperty('--duet-gap',Math.min(18,Math.max(4,Math.floor((height-size*11.8-12)/4)))+'px')
 const limit=width/size-.18
 spaceBeats(timeline)
 const length=a=>a.reduce((n,s,j)=>n+s.w+(j?s.space:0),0)
 function fit(a){
  const want=length(a)
  if(want<=limit)return true
  const min=a.reduce((n,s)=>n+s.min,0)
  if(min>limit)return false
  const ratio=(limit-min)/Math.max(.01,want-min)
  for(const s of a){
   s.w=s.min+(s.w-s.min)*ratio
   s.space*=ratio
  }
  return true
 }
 const paired=visible.find(v=>v.l.source)
 let blocks
 if(paired?.l.exchange||paired&&length(timeline)>limit){
  const cut=Math.min(...visible.filter(v=>v.l.source).map(v=>v.l.source[1].start_ms))
  const halves=[timeline.filter(s=>s.at<cut),timeline.filter(s=>s.at>=cut)]
  if(halves.every(a=>a.length)){
   for(const a of halves){
    a[0].space=0
    if(paired.l.exchange&&!fit(a)){
     for(const s of a){s.w=s.min;s.space=0}
    }
   }
   if(paired.l.exchange||halves.every(a=>length(a)<=limit))blocks=halves
  }
 }
 if(q&&fit(timeline))blocks=[timeline]
 if(!blocks){
  if(length(timeline)<limit*1.30&&fit(timeline))blocks=[timeline]
  else{
   blocks=lyricBlocks(timeline,limit)
   if(blocks.length>2){
    // 先寻找能装下的对称折行点，避免只多出几个字就缩小整页。
    const cuts=timeline.map((slot,j)=>j).filter(j=>j>0).sort((a,b)=>Math.abs(a-timeline.length/2)-Math.abs(b-timeline.length/2))
    const minWidth=a=>a.reduce((n,s)=>n+s.min,0)
    const cut=cuts.find(j=>minWidth(timeline.slice(0,j))<=limit&&minWidth(timeline.slice(j))<=limit)
    if(cut){
     blocks=[timeline.slice(0,cut),timeline.slice(cut)]
     for(const a of blocks){a[0].space=0;fit(a)}
    }else{
     for(const s of timeline){s.w=s.min;s.space=Math.min(s.space,.28)}
     blocks=lyricBlocks(timeline,limit)
    }
   }
  }
 }
 box.classList.toggle('compact',blocks.length>1)
 const widest=Math.max(...blocks.map(length))+.1
 const actualSize=Math.min(size,width/widest)
 if(q)box.style.setProperty('--row-size',actualSize+'px')
 // 普通句仍居中。长句先用右侧余白，再折行。所有行共用同一余白。
 box.style.setProperty('--balance',Math.max(0,Math.min(side,width-actualSize*widest))+'px')
 for(let block of blocks){
 const band=node('band')
 const positions=new Map(block.map((slot,j)=>[slot.at,2*j+2]))
 for(let v of visible){
  let {l,k,name,color,pair}=v
  const sg=each(v).filter(n=>positions.has(n.start_ms))
  if(!sg.length)continue
  if(d.id===6&&(prefs.numbers||panelShown())){
   if([51,55,86,90].includes(l.first_bar))name+=k?' · 下声':' · 上声'
   else if(l.id==='06.24.19')name+=' · 主旋律'
   else if(l.id==='06.23.18')name+=' · 応答'
  }

  const row=node('line');row.style.setProperty('--c',color)
  let title=node('roleset')
  if(pair){
   row.classList.add('both');row.style.setProperty('--first',inks[0]);row.style.setProperty('--second',inks[1])
   title.append(roleLabel(l.role,k),roleLabel(pair.name,pair.k))
  }else title.append(roleLabel(name,k))
  if(q){title.classList.add('dualKeys');title.prepend(rowKeys(q))}
  const cue=title;row.append(title)
  let holder=node((prefs.numbers?'degrees':'words')+' aligned')
  holder.lang='ja'
  holder.style.gridTemplateColumns=block.flatMap(z=>[z.space+'em',z.w+'em']).join(' ')
  holder.style.fontSize=actualSize+'px'
  if(prefs.numbers)for(let j=1;j<block.length;j++){
   const slot=block[j]
   const split=q&&slot.at>=q.at&&block[j-1].at<q.at
   if(slot.bar===block[j-1].bar&&!split)continue
   const mark=node('measure-mark'+(split?' modBar':''))
   mark.setAttribute('aria-hidden','true')
   mark.style.gridColumnStart=positions.get(slot.at)
   mark.style.transform='translateX('+(-slot.space/2)+'em)'
   holder.append(mark)
  }
  for(let j=0;j<sg.length;j++){
   const n=sg[j];let elem
   const col=positions.get(n.start_ms)
   if(prefs.numbers){
    elem=noteCell(n,notes[l.notes[l.notes.indexOf(n.id)-1]])
    if(q&&n.midi!=null){
     const pair=degreePair(n,q)
     elem.querySelector('.number').replaceWith(pair)
     elem.title+='　'+pair.title
     elem.classList.toggle('altered',pair.children[0].textContent.length>1||pair.children[1].textContent.length>1)
    }
   }
   else{
    // 空格独立为文本节点，不继承当前字的下划线。
    const label=n.display
    const slot=node('wordslot')
    slot.style.gridColumnStart=col;slot.dataset.time=n.start_ms;holder.append(slot)
    const word=label.trim(),suffix=n.tail?.unit
    elem=document.createElement('span')
    elem.textContent=suffix?word.slice(0,-suffix.length):word
    slot.append(elem)
    const end=n.word_end_ms
    cells.push({elem,s:n.start_ms,e:n.tail?.start_ms??end,cue,l,first:j===0})
    if(suffix){
     const tail=document.createElement('span');tail.className='short';tail.textContent=suffix
     slot.append(tail);cells.push({elem:tail,s:n.tail.start_ms,e:end,cue,l})
    }
    continue
   }
   elem.style.gridColumnStart=col;elem.dataset.time=n.start_ms
   holder.append(elem)
   const cell={elem,s:n.start_ms,e:singEnd.get(n),wordEnd:n.word_end_ms,cut:n.tail?.start_ms,cue,l,first:j===0}
  if(q&&n.midi!=null&&cell.e>q.at){
   cell.switchAt=n.start_ms===firstNew.get(l)?q.at:Math.max(n.start_ms,q.at)
  }
  if(!prefs.numbers&&prefs.changes&&pivots.has(n)){
   cell.pivot=pivots.get(n);cell.hint=pivotHint(n);title.append(cell.hint)
  }
  cells.push(cell)
  }
  row.append(holder);band.append(row)
 }
 box.append(band)
 }

}
function show(t){
 time=t;$('seek').value=t
 const clock=fmt(t)
 if($('left').textContent!==clock){$('left').textContent=clock;seek.setAttribute('aria-valuetext',clock+' / '+fmt(clipmax))}
 rail.style.setProperty('--pos',asPercent(t))
 const beat=vocalText()?null:instrumentTime(t)
 const bar=beat==null?barAt(t):d.bars.find(b=>b[1]<=beat&&beat<b[2])
 const measure=bar?'Bar '+bar[0]:''
 if($('measure').textContent!==measure)$('measure').textContent=measure
 const entry=keyChanges.findLast(([at])=>at<=t),keyInfo=entry[1]
 const label=!prefs.key?'':keyName(keyInfo),tonic=!prefs.key?'':'　1 = '+keyInfo[2]
 if($('centerName').textContent!==label)$('centerName').textContent=label
 if($('tonicName').textContent!==tonic)$('tonicName').textContent=tonic
 const item=(l,k)=>({l,k,name:tracks[k].name,color:inks[k]})
 let visible=!vocalText()?[]:tracks.map((tr,k)=>{
  const l=matching(tr.ln,t)||tr.ln.find(l=>early.get(l)<=t&&t<holdTo.get(l))
  return l?item(l,k):null
 }).filter(Boolean)
 // 正在唱的一组优先于别组预告。
 const anchor=visible.find(v=>v.l.start_ms<=t)||visible.slice().sort((a,b)=>a.l.start_ms-b.l.start_ms)[0]
 if(anchor&&partners.has(anchor.l)){
  const q=partners.get(anchor.l),k=tracks.findIndex(r=>r.staff===q.staff)
  visible=[anchor,item(q,k)].sort((a,b)=>a.k-b.k)
 }
 if(visible.length===2&&Math.min(...visible.map(v=>v.l.end_ms))<=Math.max(...visible.map(v=>v.l.start_ms))){
  visible=[visible.sort((a,b)=>a.l.start_ms-b.l.start_ms)[0]]
 }
 if(!prefs.numbers&&!panelShown()&&visible.length===2){
  const [a,b]=visible
  const onsets=l=>l.notes.map(id=>notes[id]).filter(n=>n.unit).map(e=>e.start_ms).join()
  if(a.l.text===b.l.text&&a.l.start_ms===b.l.start_ms&&a.l.end_ms===b.l.end_ms&&onsets(a.l)===onsets(b.l)){
   a.pair=b;visible.pop()
  }
 }
 bridge=guideAt(t)
 const q=bridge?.change
 if(q?.parts?.length)visible=q.parts.map(v=>({...v,color:inks[v.k]}))
 // 预告只占底部的固定一行。合唱并为一行时，两位歌手的本句都要跳过。
 const next=vocalText()&&pages.find(q=>q.start_ms>t&&!visible.some(v=>v.l.id===q.id||v.pair?.l.id===q.id||v.l.notes.includes(q.notes[0])))
 const key=(bridge?[q?.at,bridge.lead?.at,t>=bridge.lead?.second].join('/')+'|':'')+visible.map(v=>v.l.id+v.name+(v.pair?.l.id||'')).join('-')+'-'+(!visible.length?next?.id:'')
 const changed=key!==sig
 if(changed){sig=key;paint(visible,t)}
 if(q)exchange(q,t)
 const ensemble=$('ensemble')
 showPivot(entry,t,changed)
 if(changed)fitScene()
 mixScore(ensemble,!vocalText()?'':!next?'Outro':t<lines[0].start_ms?'Intro':'Interlude',t,changed)
 for(const v of cells){
  let active=t>=v.s&&t<v.e,prev=t>=v.e
  v.elem.classList.toggle('done',prev)
  v.elem.classList.toggle(prefs.numbers?'now':'current',active)
  if(v.wordEnd>v.e)v.elem.classList.toggle('wordHold',prev&&t<v.wordEnd)
  if(v.cut)v.elem.classList.toggle('passing',active&&t>=v.cut)
  if(v.first){
   // 入唱前轻亮姓名，不增删文字，不移动姓名。
   const u=(t-v.l.start_ms+1200)/1200
   if((u>=0&&u<=1.16)||v.cue.style.getPropertyValue('--entry')){
    const amount=Math.max(0,Math.min(1,u*3,(1.16-u)*5))
    if(amount>0){
     v.cue.style.setProperty('--entry',(.8*amount).toFixed(3))
    }else v.cue.style.removeProperty('--entry')
   }
  }
 }
 if(prefs.names||prefs.intervals){
  const parts=prefs.names?tracks.map((tr,k)=>{
    const n=matching(tr.ev,t);return '<span style="color:'+inks[k]+'">'+stageName[tr.name]+' <b>'+(n?n.pitch||'Breath':'—')+'</b></span>'
  }):[]
  const h=matching(harmonies,t)
  if(prefs.intervals&&(!prefs.names||tracks.length>1))parts.splice(1,0,'<span style="color:#e1e9ed">'+(h?intervalName(h):'·')+'</span>')
  if(parts.join('')!==live){live=parts.join('');$('relation').innerHTML=live}
 }
 if(prefs.curve)draw(t)
 const following=prefs.next&&prefs.lyrics?next:null
 const after=$('after'),keyNext=following?.id||''
 if(after.dataset.next!==keyNext){
  after.dataset.next=keyNext;after.replaceChildren()
  if(following)after.append('Next　',...namesFor(following),'　',following.exchange?following.source[0].text:following.text)
 }
 if(!el.paused&&!document.hidden)guide(t)
}
let audioCtx=null,tones=new Map(),noticeTimer
function notifyPlayer(text){
 const notice=$('notice')
 clearTimeout(noticeTimer)
 notice.textContent=text
 notice.hidden=!text
 if(text)noticeTimer=setTimeout(()=>notifyPlayer(''),3500)
}
function silent(k){
 const a=tones.get(k);if(!a)return
 const t=audioCtx.currentTime;a.g.gain.cancelAndHoldAtTime?.(t)
 a.g.gain.setTargetAtTime(.00001,t,.009);a.o.stop(t+.06);tones.delete(k)
}
function hush(){for(const k of Array.from(tones.keys()))silent(k)}
function prepare(){
 if(!$('hint').value)return
 try{audioCtx??=new (window.AudioContext||window.webkitAudioContext)();if(audioCtx.state==='suspended')audioCtx.resume()}catch(e){$('hint').value='';notifyPlayer('ガイド音を再生できません。')}
}
function guide(t){
 const sel=$('hint').value
 if(!sel||el.paused||!audioCtx||el.seeking||el.readyState<2){hush();return}
 let sounding=new Set()
 tracks.forEach((tr,k)=>{
  let n=matching(tr.ev,t)
  if(!n||!n.hz||!(sel==='all'||sel===String(tr.staff))||sounding.has(n.midi)){silent(k);return}
  sounding.add(n.midi)
  const prev=tones.get(k)
  if(prev?.id===n.id)return
  if(prev&&(n.tie&1)&&prev.midi===n.midi&&prev.end===n.start_ms){prev.id=n.id;prev.end=n.end_ms;return}
  silent(k)
  const o=audioCtx.createOscillator(),g=audioCtx.createGain(),now=audioCtx.currentTime
  o.type=k?'sine':'triangle';o.frequency.value=n.hz
  g.gain.setValueAtTime(0,now);g.gain.linearRampToValueAtTime(k?.095:.11,now+.018)
  g.gain.setTargetAtTime(k?.067:.084,now+.03,.18)
  o.connect(g).connect(audioCtx.destination);o.start(now)
  o.stop(now+Math.max(.08,((tr.ev.find(e=>e.start_ms>=n.end_ms&&!(e.tie&1))?.start_ms??clipmax)-t)/1000/el.playbackRate+.12))
  tones.set(k,{o,g,id:n.id,midi:n.midi,end:n.end_ms})
 })
}
function stop(){el.pause();hush();cancelAnimationFrame(frame);playLabel(false)}
function jump(t){
 if($('loop').checked&&(t<range[0]||t>range[1]))$('loop').checked=false
 t=Math.max(clipbase,Math.min(clipmax,t));hush();el.currentTime=(t-clipbase)/1000;show(t)
}
function anim(){
 let t=clipbase+el.currentTime*1000
 if($('loop').checked&&t>=range[1]-5){jump(range[0]);t=range[0]}
 if(el.paused){hush();return}
 show(t);frame=requestAnimationFrame(anim)
}
async function play(automatic=false){
 if(!el.paused){stop();return}
 prepare()
 if(time>=clipmax-25)jump($('loop').checked?range[0]:clipbase)
 let launch=jumpId
 try{el.playbackRate=+$('rate').value;await el.play();if(launch!==jumpId||el.paused)return;playLabel(true);cancelAnimationFrame(frame);anim()}
 catch(e){
  if(launch!==jumpId||e.name==='AbortError'||(automatic&&e.name==='NotAllowedError'))return
  notifyPlayer('再生できません。もう一度お試しください。')
 }
}
// 按总谱 workTitle 显示曲名，保留素材文件的短名和既有链接。
const fullTitles=['','wi(l)d-screen baroque','わがままハイウェイ','MEDAL SUZDAL PANIC ◎○●','ペン：力：刀','美しき人 或いは其れは','スーパー スタァ スペクタクル']
function flowers(song){
 return Object.values(song.roles).map(name=>{
  const item=document.createElement('span')
  item.className='flower';item.setAttribute('aria-hidden','true')
  item.style.setProperty('--role',song.colors[name].base)
  return item
 })
}
function songHeading(){
 $('cast').replaceChildren(...flowers(d))
 $('picker').setAttribute('aria-label','选曲，'+fullTitles[d.id]+'，'+Object.values(d.roles).join('、'))
 $('title').textContent=fullTitles[d.id]
 document.title=fullTitles[d.id]+' · 整曲跟唱'
 for(const row of $('song').children)row.setAttribute('aria-current',+row.dataset.song===d.id)
}
function detail(song){
 const box=node('detail')
 const b=document.createElement('b'),s=document.createElement('span')
 b.textContent=fullTitles[song.id];b.lang='ja'
 s.className='cast';s.append(...flowers(song))
 box.append(b,s)
 return box
}
function makeLibrary(){
 for(const song of data){
  const b=document.createElement('button')
  b.dataset.song=song.id
  b.setAttribute('aria-label',[fullTitles[song.id],Object.values(song.roles).join('、'),fmt(song.duration_ms)].join('，'))
  b.append(detail(song),node('duration',fmt(song.duration_ms)))
  b.onclick=()=>{
   $('library').close()
   if(d.id!==song.id){resetHash();choose(song.id)}
  }
  $('song').append(b)
 }
}
// 唱段沿用起唱前的核听时间。长器乐段按小节起拍分开，短换气和同一乐句的续唱合并。
const startsBySong=[
 [],
 [1,48,75,87,105,128],
 [1,44,77,101,120,146,168,204],
 [1,60,94,140,191,217,262,279],
 [1,54,66,113,137,171,186,210,236],
 [1,31,59,93,131,175,187,246,286,319],
 [1,22,51,67,86,99,123,139,163,179,195,223,247]
]
let regions=[],previewRegion=null
function planRegions(){
 // 整轨缺失时逐个提供可用的原声片段，下方滑块只覆盖当前文件。
 if(!sourceOK)return pool.map(q=>({start:q[3],end:q[4],m:q[1],clip:q}))
 const result=startsBySong[d.id].map(m=>{
  const intended=m===1?0:d.starts[m]??barTime(m)
  const priorEnd=Math.max(0,...lines.filter(l=>l.first_bar<m).map(l=>l.end_ms))
  return {m,start:Math.max(intended,priorEnd)}
 })
 result.forEach((zone,i)=>zone.end=result[i+1]?.start??d.duration_ms)
 return result
}
function selectRange(span){
 range=span;$('loop').checked=false
 if(sourceOK)drawRange()
}
function drawRange(){
 const full=sourceOK&&range[0]===0&&range[1]===d.duration_ms
 for(const zone of regions){
  const selected=sourceOK?(!full&&zone.start<=range[0]&&range[0]<zone.end):zone.start===clipbase
  zone.button.setAttribute('aria-pressed',selected)
 }
 $('repeat').title='循环选段　'+fmt(range[0],true)+' – '+fmt(range[1],true)
}
function asPercent(t){return Math.max(0,Math.min(100,100*(t-clipbase)/(clipmax-clipbase)))+'%'}
function selectRegion(zone){
 hidePeek();resetHash()
 const loop=$('loop').checked,wasPlaying=!el.paused
 selectRange([zone.start,zone.end])
 if(zone.clip){
  loadClip(zone.clip,zone.start)
  if(wasPlaying)play()
 }else jump(zone.start)
 $('loop').checked=loop
}
function showRegion(zone){
 if(previewRegion===zone.button)return
 hidePeek();previewRegion=zone.button
 previewRegion.classList.add('inspect')
 $('peekTime').textContent=zone.label
 $('peekText').textContent=prefs.lyrics?zone.text:''
 positionPeek((zone.a+zone.b)/2)
}
function bands(){
 const lane=$('bands');lane.replaceChildren()
 regions=planRegions()
 for(const [j,zone] of regions.entries()){
  const {start,end,m}=zone
  zone.a=sourceOK?start/d.duration_ms:j/regions.length
  zone.b=sourceOK?end/d.duration_ms:(j+1)/regions.length
  const b=zone.button=document.createElement('button')
  b.className='region'
  b.style.left=(100*zone.a)+'%';b.style.width=(100*(zone.b-zone.a))+'%'
  const field=document.createElement('span');field.className='field'
  field.setAttribute('aria-hidden','true');b.append(field)
  const sung=lines.filter(l=>l.start_ms<end&&l.end_ms>start)
  for(const l of sung){
   const k=tracks.findIndex(tr=>tr.staff===l.staff)
   const note=document.createElement('i')
   const a=Math.max(start,l.start_ms),z=Math.min(end,l.end_ms)
   note.style.cssText='top:'+(tracks.length===1?50:34+32*k)+'%;left:'+100*(a-start)/(end-start)+'%;width:'+100*(z-a)/(end-start)+'%;background:'+colors[k]
   field.append(note)
  }
  if(!sung.length){
   const line=document.createElement('i');line.className='empty';field.append(line)
  }
  zone.label=fmt(start)+' – '+fmt(end)+'　'+('Bar '+m)
  zone.text=sung[0]?.text||(m===1?'Intro':j===regions.length-1?'Outro':'Interlude')
  b.setAttribute('aria-label',zone.label+'　'+zone.text)
  b.onfocus=()=>{if(b.matches(':focus-visible'))showRegion(zone)}
  b.onblur=hidePeek
  b.onclick=e=>{if(!e.detail)selectRegion(zone)}
  lane.append(b)
 }
 $('needle').classList.toggle('local',!sourceOK)
 $('seek').min=clipbase;$('seek').max=clipmax;$('right').textContent=fmt(clipmax)
}
// 拖过分区只预览，松手后才跳一次。色带与下方原生滑块的点击范围不重叠。
const lanes=$('bands')
function regionAt(e){
 const r=lanes.getBoundingClientRect(),u=(e.clientX-r.left)/r.width
 return regions.find(z=>u<z.b)??regions.at(-1)
}
lanes.onpointerdown=e=>{
 if(!e.isPrimary||e.button!==0)return
 lanes.setPointerCapture(e.pointerId);showRegion(regionAt(e))
}
lanes.onpointermove=e=>{if(e.isPrimary)showRegion(regionAt(e))}
lanes.onpointerup=e=>{
 if(!lanes.hasPointerCapture(e.pointerId))return
 const r=lanes.getBoundingClientRect()
 lanes.releasePointerCapture(e.pointerId)
 if(e.clientX<r.left-12||e.clientX>r.right+12||e.clientY<r.top-24||e.clientY>r.bottom+24)hidePeek()
 else selectRegion(regionAt(e))
}
lanes.onpointercancel=lanes.onpointerleave=hidePeek
function loadClip(q,target){
 q=q||pool[0]
 sourceOK=false;clipbase=q[3];clipmax=q[4];el.src=q[5];el.load()
 range=[Math.max(range[0],clipbase),Math.min(range[1],clipmax)]
 if(range[0]>=range[1])range=[clipbase,clipmax]
 bands();drawRange();jump(target)
}
el.onerror=()=>{
 if(sourceOK&&pool.length){
  const q=pool.find(v=>v[3]<=time&&time<v[4])||pool[0]
  loadClip(q,time>=q[3]&&time<q[4]?time:q[3])
  notifyPlayer('試聴用の音源に切り替えました。')
 }else{
  stop()
  notifyPlayer('音源を読み込めませんでした。')
 }
}
function choose(i,span){
 const changed=d?.id!==i
 stop();jumpId++;hidePeek();notifyPlayer('')
 if(changed){
  d=data[i-1]
  notes=Object.fromEntries(d.notes.map(e=>[e.id,e]));lines=d.phrases;harmonies=d.harmony
  pages=pageLines(lines);barTick=[0,0]
  for(const len of d.barLengths)barTick.push(barTick.at(-1)+len)
  tracks=Object.entries(d.roles).map(([s,name])=>({name,staff:+s,ev:d.notes.filter(n=>n.staff==s),ln:pages.filter(l=>l.staff==s)}))
  planSong();planForeground();planPivots();planCues();preparePaper()
  colors.splice(0,colors.length,...tracks.map(tr=>d.colors[tr.name].base))
  inks.splice(0,inks.length,...tracks.map(tr=>d.colors[tr.name].text))
  let nn=d.notes.flatMap(n=>n.midi===null?[]:[n.midi]);high=Math.max(...nn);low=Math.min(...nn)
  pool=d.clips||[]
  $('hint').replaceChildren(new Option('关闭',''),...tracks.map(tr=>new Option(tr.name,tr.staff)))
  if(tracks.length>1)$('hint').add(new Option('两人','all'))
  el.volume=1;guideLabel()
  songHeading()
  sourceOK=true;clipbase=0;clipmax=d.duration_ms;bands()
  el.src=d.audio;el.load()
 }
 selectRange(span||[0,d.duration_ms])
 sig=''
 if(sourceOK)jump(range[0])
 else loadClip(pool.find(q=>q[3]<=range[0]&&range[0]<q[4]),range[0])
 el.playbackRate=+$('rate').value
}
function byHash(){
 const key=location.hash.slice(1)
 const track=key.match(/^track-(\d+)$/)
 if(track&&data.some(song=>song.id===Number(track[1]))){
  choose(Number(track[1]))
  return
 }
 const aliases={medal72:'m73',medal204:'m204',sss72:'sss71',sss75:'sss77',sss78:'sss77',sss194:'sss193',sss247:'sss248'}
 const name=Object.hasOwn(aliases,key)?aliases[key]:key
 if(!Object.hasOwn(bookmarks,name)){choose(6);return}
 const [id,start,end]=bookmarks[name]
 choose(id,[start,end])
}
window.onhashchange=byHash
function resetHash(){try{history.replaceState(null,'','#')}catch{}}
// 弹层在桌面贴近入口，窄屏从底部打开。切换曲目和选择起点不占主画面的高度。
function placePanel(){
 const panel=document.querySelector('dialog[open]')
 if(!panel)return
 panel.style.left=panel.style.top=''
 if(matchMedia('(max-width:540px)').matches)return
 const anchor=$(panel.dataset.anchor).getBoundingClientRect(),box=panel.getBoundingClientRect()
 const start=panel.id==='views'?anchor.right-box.width:anchor.left
 const x=Math.max(12,Math.min(start,document.documentElement.clientWidth-box.width-12))
 const y=anchor.bottom+9+box.height<=innerHeight-12?anchor.bottom+9:Math.max(12,Math.min(innerHeight-12-box.height,anchor.top-box.height-9))
 panel.style.left=x+'px';panel.style.top=y+'px'
}
for(const control of document.querySelectorAll('[aria-haspopup=dialog]')){
 const panel=$(control.getAttribute('aria-controls'))
 panel.dataset.anchor=control.id
 control.setAttribute('aria-expanded','false')
 control.onclick=()=>{
  hidePeek();control.setAttribute('aria-expanded','true')
  panel.showModal();placePanel()
  panel.querySelector('[aria-current=true]')?.focus({preventScroll:true})
 }
 panel.onclose=()=>control.setAttribute('aria-expanded','false')
 panel.querySelector('.cap button')?.addEventListener('click',()=>panel.close())
 panel.onclick=e=>{
  if(e.target!==panel)return
  const box=panel.getBoundingClientRect()
  if(e.clientX<box.left||e.clientX>box.right||e.clientY<box.top||e.clientY>box.bottom)panel.close()
 }
}
function playLabel(playing){
 const label=playing?'暂停':'播放'
 $('go').classList.toggle('playing',playing)
 $('go').setAttribute('aria-label',label);$('go').title=label+' · 空格'
}
function guideLabel(){
 const v=$('hint').value
 $('guideText').textContent=v?$('hint').selectedOptions[0].text:'导唱'
 $('guidecolor').classList.toggle('active',!!v)
 $('guidecolor').style.setProperty('--voice',d.colors[d.roles[v]]?.text||'var(--mint)')
}
// 人声小节读原时间，器乐小节逆算谱面时钟。无定位的小节不猜起拍。
function barTime(n){
 const row=d.bars.find(r=>r[0]===n)
 if(!row)return null
 const t=row[1],at=instrumentTime(t,0)
 return [t,at].find(x=>barAt(x)===row&&barAt(x-1)!==row)??[t,at].find(x=>barAt(x)===row)??null
}
$('go').onclick=()=>play();$('back').onclick=()=>jump(range[0])
$('next').onclick=()=>{
 const next=lines.find(l=>l.start_ms>time+1201)
 if(next)jump(next.start_ms-1200)
 else jump(range[0])
}
// 预览与主画面共用同一小节时钟。移动指针只预览，拖动或点按才改变播放位置。
function barAt(t){
 const beat=vocalRuns.some(run=>t>=run.a&&t<run.b)?t:instrumentTime(t)
 return d.bars.find(r=>r[1]<=beat&&r[2]>beat)
}
const seek=$('seek'),rail=$('rail'),peek=$('preview')
function hidePeek(){
 peek.hidden=true
 if(previewRegion){previewRegion.classList.remove('inspect');previewRegion=null}
}
function peekAt(t){
 hidePeek()
 const bar=barAt(t),line=matching(lines,t)
 $('peekTime').textContent=fmt(t,true)+(bar?'　Bar '+bar[0]:'')
 $('peekText').textContent=!prefs.lyrics?'':line?line.text:t>=clipmax?'End':'Instrumental'
 positionPeek((t-clipbase)/(clipmax-clipbase))
}
function positionPeek(ratio){
 peek.hidden=false
 const x=rail.clientWidth*ratio
 peek.style.left=Math.max(0,Math.min(x-peek.offsetWidth/2,rail.clientWidth-peek.offsetWidth))+'px'
}
seek.onpointermove=e=>{
 const box=rail.getBoundingClientRect()
 const u=Math.min(1,Math.max(0,(e.clientX-box.left)/box.width))
 peekAt(clipbase+u*(clipmax-clipbase))
}
seek.onpointerleave=seek.onpointercancel=seek.onblur=hidePeek
seek.onpointerup=e=>{if(e.pointerType!=='mouse')hidePeek()}
seek.oninput=()=>{jump(+seek.value);peekAt(time)}
seek.onchange=hidePeek
seek.onkeydown=e=>{
 const steps={ArrowLeft:-1,ArrowRight:1,ArrowDown:-1,ArrowUp:1}
 if(!Object.hasOwn(steps,e.key))return
 e.preventDefault();jump(time+steps[e.key]*(e.shiftKey?100:1000));peekAt(time)
}
seek.onkeyup=hidePeek
$('loop').onchange=()=>{if($('loop').checked&&(time<range[0]||time>=range[1]))jump(range[0])}
$('rate').onchange=()=>{hush();el.playbackRate=+$('rate').value;$('speedText').textContent=el.playbackRate+'×'}
$('hint').onchange=()=>{hush();prepare();guideLabel();el.volume=$('hint').value?.62:1;if(!el.paused)guide(time)}
el.onended=()=>{if(!el.ended)return;if($('loop').checked){jump(range[0]);play()}else{stop();show(clipmax)}}
el.onpause=hush;el.onwaiting=hush;el.onseeking=hush
document.addEventListener('visibilitychange',()=>{if(document.hidden)hush()})
let viewWidth=$('viewport').clientWidth,viewHeight=$('viewport').clientHeight
window.onresize=()=>{
 placePanel();hidePeek()
 const w=$('viewport').clientWidth,h=$('viewport').clientHeight
 if(w!==viewWidth||h!==viewHeight){viewWidth=w;viewHeight=h;sig='';viewLayout();preparePaper();show(time)}
}
document.onkeydown=e=>{
 if(e.code!=='Space'||e.defaultPrevented||document.querySelector('dialog[open]'))return
 if(e.target.closest('select,button:focus-visible,input[type=checkbox]'))return
 e.preventDefault();if(!e.repeat)play()
}
makeLibrary()
viewLayout();byHash()
if(el.hasAttribute('data-autostart')&&(!location.hash||/^#track-0?[1-6]$/.test(location.hash)))play(true)
