// VexFlow 负责制谱。这里把小节快照转换成各声部的音符，再按录音游标移动 SVG 谱面。
const VF=Vex.Flow
const keyNames=['Cb','Gb','Db','Ab','Eb','Bb','F','C','G','D','A','E','B','F#','C#']
const sharp='FCGDAEB',flat='BEADGCF'
const svgEl=(tag,attrs={})=>{
 const e=document.createElementNS('http://www.w3.org/2000/svg',tag)
 for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v)
 return e
}
// 只有断开或换调时才另起一幅。编配的分句用于安排上下两行，换手不打断滚动。
function planSpreads(music=[...d.staffMusic,...d.backing].sort((a,b)=>a.a-b.a)){
 const byBar=new Map(),drums=new Map(d.snare.map(v=>[v.m,v]))
 let group=[]
 for(const [index,bar]of music.entries()){
  const drum=drums.get(bar.m)
  if(drum){
   bar.drum=drum
   const notes=drum.hits.map(([t,h,a,b])=>[t,h,'B4',null,0,a,b])
   bar.drumPart={staff:drum.staff,name:drum.name||'小军鼓',ink:partInks['小军鼓'],notes,doubling:[],cues:[]}
  }
  if(!bar.parts.length&&!drum)continue
  const prev=group.at(-1)
  // 短过门和接续的乐器保持同一幅。过长的伴奏只在歌词遮盖且没有延音时分幅。
  const continuing=prev&&bar.parts.some(p=>{
   const last=prev.parts.find(q=>p.staff===q.staff)?.notes.at(-1)
   return last&&p.notes[0][5]-last[6]<=420
  })
  const held=bar.parts.some(p=>p.notes[0][4]&1)
  const next=music[index+1],after=music[index+2]
  const short=next&&next.a===bar.b&&next.fifths===bar.fifths&&(next.back||
   after?.back&&after.a===next.b&&after.fifths===bar.fifths&&next.b-bar.a<3800)
  if(!prev||prev.b!==bar.a||prev.fifths!==bar.fifths||!prev.parts.length!==!bar.parts.length||
     (prev.back&&bar.back&&group.length>=36&&!held)||(prev.back&&!bar.back&&group.at(-2)?.back&&!short&&!continuing))group=[]
  group.push(bar);byBar.set(bar,group)
 }
 // 以连续演奏的段落为单位排谱。即使中途换调或切入人声，也要接续上一幅的分行。
 let chain=[],end
 const finish=()=>{if(chain.length)planLines(chain);chain=[]}
 for(const spread of new Set(byBar.values())){
  const groups=groupParts(spread)
  // 即使某幅只有两把乐器，同一对声部连续跨幅时也允许提前沿用下一幅的分行。
  const pair=spread.some(b=>b.parts.length===2)
  const count=pair?2:Math.max(...groups.map(g=>g.lines.length))
  if(end!==spread[0].a||!count)finish()
  end=spread.at(-1).b
  if(count)for(const g of groups){
   g.size=count
   g.page=g===groups[0]
   chain.push(g)
  }
  layouts.set(spread,groups)
 }
 finish()
 // 仅在整幅确实用不到第二行时合并。临时休止的音区保留原位。
 for(const spread of new Set(byBar.values())){
  const groups=layouts.get(spread)
  if(groups[0].lines.length!==2)continue
  const blank=[0,1].find(i=>groups.every(g=>!g.lines[i].length))
  if(blank!==undefined)for(const g of groups){g.lines.splice(blank,1);g.clefs.splice(blank,1)}
 }
 return byBar
}
const layouts=new WeakMap()
// 根据同拍的实际音型寻找声部关系，同族乐器也可能分别走两种节奏。
// 两个以上小节均有密集的三连音对二分节奏，且另有低音时，把独立织体留给中间行。
function pulsePair(a,b){
 return a.notes.length>=3&&a.notes.length===b.notes.length&&
  a.notes.every((n,i)=>n[0]===b.notes[i][0]&&n[1]===b.notes[i][1])
}
function counterline(group){
 const candidates=new Map()
 for(const b of group.bars){
  if(b.back||b.parts.length!==4)continue
  const triplets=b.parts.filter(p=>p.notes.length>=6&&p.notes.every(n=>[80,160,320].includes(n[1])))
  if(triplets.length!==2||!pulsePair(...triplets))continue
  const [other,bass]=b.parts.filter(p=>!triplets.includes(p)).sort((p,q)=>q.notes.length-p.notes.length)
  if(other.notes.length<6||!other.notes.every(n=>n[1]%120===0)||Math.max(...bass.notes.map(n=>n[3]))>=59)continue
  const mean=p=>p.notes.reduce((sum,n)=>sum+n[3],0)/p.notes.length
  const pair=triplets.map(mean)
  if(Math.min(...pair,mean(other))<55||Math.max(...pair)-Math.min(...pair)>14)continue
  const between=mean(other)>Math.max(...pair)+6?triplets:[other]
  const key=between.map(p=>p.staff).sort().join('/')
  candidates.set(key,(candidates.get(key)||0)+1)
 }
 const winner=[...candidates].sort((a,b)=>b[1]-a[1])[0]
 return winner&&winner[1]>=2?winner[0].split('/').map(Number):[]
}
// 连续同节奏且音区相邻的两条旋律尽量同排。短暂撞在同一拍的音不算。
function pulseLinks(tracks,bars){
 const links=[]
 for(const [i,p]of tracks.entries())for(const q of tracks.slice(i+1)){
  let count=0,shared=0
  for(const b of bars){
   const a=b.parts.find(v=>v.staff===p.staff),z=b.parts.find(v=>v.staff===q.staff)
   if(!a||!z)continue
   shared++
   if(pulsePair(a,z)&&a.notes.every((n,j)=>Math.abs(n[3]-z.notes[j][3])<=12))count++
  }
  if(count>=2&&count>=shared*.7)links.push([p,q,Math.min(48,10+6*count)])
 }
 return links
}
function groupParts(spread){
 const chunks=[]
 let ids=new Set()
 for(const bar of spread){
  const more=bar.parts.map(p=>p.staff)
  if(chunks.at(-1)?.[0].phrase!==bar.phrase||new Set([...ids,...more]).size>4){
   chunks.push([]);ids.clear()
  }
  chunks.at(-1).push(bar);more.forEach(s=>ids.add(s))
 }
 const groups=chunks.map(bars=>({bars,lines:layoutParts(bars)}))
 // 为独立旋律保留中间行，避免抽出乐器后其余声部被重新分配。
 const solo=d.id===2&&spread.some(b=>b.m===213)?8:d.id===4&&spread.some(b=>b.m===175)?19:0
 if(!solo&&!spread.some(b=>b.drum)){
  const divide=groups.map(counterline)
  // 同一幅的反复动机在唱段下或改奏长音时也保持分层，不让持续声部换行。
  const paired=divide.find(ids=>ids.length===2)
  if(paired)for(const [i,g]of groups.entries()){
   if(divide[i].length)continue
   const voices=g.lines.flat()
   if(voices.some(t=>paired.includes(t.staff))){
    const mid=voices.filter(t=>paired.includes(t.staff)&&t.score/t.dur>=55&&t.score/t.dur<=81)
    // 铺在高处的长音，最高层独立，其余和声留在中行。
    if(voices.every(t=>t.score/t.dur>=62)&&voices.length>1&&voices.every(t=>t.events.length<=g.bars.length)){
     divide[i]=voices.slice(1).map(t=>t.staff)
    }else divide[i]=mid.map(t=>t.staff)
   }
  }
  if(divide.some(ids=>ids.length))for(const [i,g]of groups.entries()){
   const separate=t=>divide[i].includes(t.staff)
   g.middle=g.lines.flat().filter(separate)
   g.lines=g.lines.map(list=>list.filter(t=>!separate(t)))
  }
 }
 if(solo&&!spread.some(b=>b.drum)){
  for(const g of groups){
   const separate=t=>t.staff===solo||(d.id===4&&g.bars[0].m===183&&t.name==='第二小提琴')
   g.middle=g.lines.flat().filter(separate)
   g.lines=g.lines.map(list=>list.filter(t=>!separate(t)))
  }
 }
 return groups
}
function systems(spread){
 const groups=layouts.get(spread)
 const rows=Array.from({length:Math.max(...groups.map(g=>g.lines.length))},
  ()=>({events:[],parts:new Map(),clefs:new Map(),heads:new Map()}))
 for(const {bars,lines,clefs}of groups){
  rows.forEach((row,i)=>{
   const tracks=lines[i],prev=row.last,clef=clefs[i]
   const id=clef.clef
   if(!row.heads.has(id))row.heads.set(id,{...clef})
   for(const b of bars){
    row.parts.set(b,tracks)
    row.clefs.set(b,{clef,id,change:b===bars[0]&&!!prev&&id!==prev.clef})
   }
   row.last=clef
  })
 }
 if(spread.some(b=>b.drum))rows.push({drum:true,events:[],heads:new Map([['drum',{clef:'percussion'}]])})
 return rows
}
const trebleOnly=p=>p.upperSolo||['小号','高音小号','柔音号'].includes(p.name)

// 每件乐器在六首里固定用色。弦乐相邻，常在同一谱行出现的两把提琴分别偏天蓝和青绿。
const partInks={
 '第一小提琴':'#79cdfa','第二小提琴':'#54d3be','中提琴':'#699ef1','大提琴':'#a495ed','低音提琴':'#8784d6',
 '短笛':'#dcf796','长笛':'#bde995','双簧管':'#f392a8','英国管':'#dc8893','单簧管':'#65cf90','低音单簧管':'#57b17b','巴松':'#d87e74',
 '高音小号':'#ffdc75','小号':'#ffc149','柔音号':'#e8b073','圆号':'#f49d65','长号':'#f47d50','低音长号':'#d96d49','大号':'#c3885d',
 '钢琴':'#ece0c4','Electric Piano':'#ecdba9','A. Sax.':'#f2ac73','竖琴':'#e6a4e8','电吉他':'#ed74ad','Bass':'#b997e3',
 '颤音琴':'#9bded7','木琴':'#e6ad7f','小军鼓':'#c6d1dc','定音鼓':'#cc819b','钟琴':'#f6f0a6','管钟':'#e8c885'
}
// 同种乐器的高低声部按整首的谱表编号分配相邻色。中途只剩一行时不换色。
const secondInks={'钢琴':'#c2c0d0','竖琴':'#ca90d7','小号':'#ffab53','长笛':'#83d6a0','双簧管':'#e77e8d'}
function partInk(p){
 return d.secondParts.has(p.staff)&&secondInks[p.name]||partInks[p.name]||'#eae5c9'
}
function planInks(){
 const top=new Map()
 const parts=[...d.staffMusic,...d.backing].flatMap(b=>b.parts)
 for(const p of parts)top.set(p.name,Math.min(p.staff,top.get(p.name)??Infinity))
 d.secondParts=new Set(parts.filter(p=>p.staff!==top.get(p.name)).map(p=>p.staff))
}
// 谱面沿用乐器的原始名称与颜色，只在显示处缩写。
const partNames={
 '第一小提琴':'Vln. I','第二小提琴':'Vln. II','小提琴':'Vln.','中提琴':'Vla.','大提琴':'Vc.','低音提琴':'Cb.',
 '短笛':'Picc.','长笛':'Fl.','双簧管':'Ob.','英国管':'E.H.','单簧管':'Cl.','低音单簧管':'B. Cl.','巴松':'Bsn.',
 '高音小号':'Picc. Tpt.','小号':'Tpt.','柔音号':'Flgh.','圆号':'Hn.','长号':'Tbn.','低音长号':'B. Tbn.','大号':'Tba.',
 '钢琴':'Pno.','Electric Piano':'E. Pno.','竖琴':'Hp.','电吉他':'E. Gtr.','颤音琴':'Vib.','木琴':'Xyl.','钟琴':'Glock.','管钟':'Chimes',
 '小军鼓':'S.D.','小鼓':'S.D.','定音鼓':'Timp.','鼓组':'Dr.','低音提琴与鼓':'Cb. + Dr.','钢琴即兴':'Pno. ad lib.'
}
const nick=name=>name.split('＋').map(n=>partNames[n]||n).join(' + ')
function layoutParts(spread){
 const tracks=new Map()
 for(const b of spread)for(const p of b.parts){
  const tr=tracks.get(p.staff)||{staff:p.staff,name:p.name,score:0,dur:0,events:[],with:new Set()}
  // 《美丽之人》木管应答与钢琴高声部同在上行，弦乐长音在后。
  if((p.lower||p.name==='双簧管')&&d.id===5&&b.m>=70&&b.m<=75)tr.upperSolo=true
  if(p.name==='钢琴'&&d.solos.some(([a,z,id])=>a<=b.m&&b.m<=z&&p.staff===id)&&p.notes.every(n=>n[3]>=60))tr.upperSolo=true
  for(const n of p.notes){tr.score+=n[3]*n[1];tr.dur+=n[1];tr.events.push(n)}
  p.doubling.forEach(n=>tr.with.add(n));tracks.set(p.staff,tr)
 }
 const ordered=[...tracks.values()].sort((a,b)=>b.score/b.dur-a.score/a.dur||a.staff-b.staff)
 const n=ordered.length
 let cut=2
 if(n===3){
  const [h,m,l]=ordered.map(v=>v.score/v.dur)
  cut=h-m>m-l?1:2
 }
 if(n===2){
  const [a,b]=ordered
  const pulse=v=>v.events.map(e=>e[5]+':'+e[6]).join(',')
  if(a.score/a.dur-b.score/b.dur>12||pulse(a)!==pulse(b)&&a.events.length+b.events.length>12)cut=1
 }
 // 小号与低弦共用低音行时，将它和中声部交换，避免把低弦写到高音谱号上。
 if(n===4&&ordered.slice(2).some(trebleOnly)){
  const k=ordered.findIndex((p,j)=>j>=2&&trebleOnly(p)),j=trebleOnly(ordered[1])?0:1
  if(!trebleOnly(ordered[j]))[ordered[k],ordered[j]]=[ordered[j],ordered[k]]
 }
 const rows=[ordered.slice(0,cut),ordered.slice(cut)].filter(v=>v.length)
 for(const tr of ordered)tr.ink=partInk(tr)
 return rows
}
// 一条延音线只发一次音。先在整曲上接好，再分行、分页，保留每个符头自己的拍位。
const tiedSpan=new WeakMap(),singEnd=new WeakMap()
function continued(n){return !!(n.tie&1)&&!n.unit&&tiedSpan.has(n)}
function planTies(){
 const prev=new Map()
 function visit(lane,n,midi,tie,start,stop){
  const last=prev.get(lane)
  if((tie&1)&&(last?.tie&2)&&midi!=null&&midi===last.midi&&Math.abs(last.stop-start)<4){
   const span=tiedSpan.get(last.n)||{start:last.start}
   span.stop=stop
   tiedSpan.set(last.n,span);tiedSpan.set(n,span)
  }
  prev.set(lane,{n,midi,tie,start,stop})
 }
 for(const tr of tracks){
  let head
  for(const n of tr.ev){
   visit(tr,n,n.midi,n.tie,n.start_ms,n.end_ms)
   if(!continued(n))head=n
   singEnd.set(head,n.end_ms)
  }
 }
 for(const bar of [...d.staffMusic,...d.backing].sort((a,b)=>a.a-b.a)){
  for(const p of bar.parts)for(const n of p.notes)visit(p.staff+'/'+p.voice,n,n[3],n[4],n[5],n[6])
 }
}
// 连线两端同时亮。起音最清楚，同一长音共用明暗包络，过线不重击。
// 收音后留下短暂余亮，快音群缩短，避免一串十六分音符盖住当前拍。
function releaseTime(e){
 const span=e.span||e
 return e.drum?240:Math.min(740,330+.45*(span.stop-span.start))
}
function noteLight(t,e){
 const span=e.span||e
 const age=t-span.start,after=t-span.stop
 if(age<0)return age < -1600?'upcoming':'ready'
 if(after<0)return 'sounding'
 if(after<releaseTime(e))return 'recent'
 return 'played'
}
function lightLevel(e,t,state){
 const span=e.span||e
 if(state==='recent'){
  const tail=releaseTime(e)
  return .16+.48*(1-smooth((t-span.stop)/tail))
 }
 const attack=1-smooth((t-span.start-290)/510)
 return .74+.26*attack
}
function measureEvents(bar){
 const out=[]
 let end=0
 function space(until){
  while(until-end>1){
   const h=[1920,1440,960,720,480,360,320,240,160,120,80,60].find(q=>q<=until-end+1)??(until-end)
   out.push({t:end,h,rest:true,start:bar.a+(bar.b-bar.a)*end/bar.len})
   end+=h
  }
 }
 for(const n of bar.notes){
  const [t,h,pitch,midi,tie,start,stop]=n
  space(t)
  const step=7*Number(pitch.at(-1))+'CDEFGAB'.indexOf(pitch[0])
  out.push({t,h,pitch,midi,tie,start,stop,step,span:tiedSpan.get(n)})
  end=t+h
 }
 space(bar.len)
 for(const e of out){
  e.tuplet=({320:3,160:3,80:3,40:3,96:5,69:7,34:7})[e.h]
  e.flags=({360:1,240:1,160:1,120:2,96:2,80:2,69:2,60:3,40:3,34:3})[e.h]||0
  e.dots=e.h===1680?2:Number([2880,1440,720,360].includes(e.h))
 }
 return out
}
// 以普通高、低音谱号的中线为基准。±7 仅用于配有独立八度虚线的音符。
// 一次考虑整幅谱：先比较每句分行后的加线数，再权衡前后换谱号和截断延音的代价。
const clefFor=center=>({clef:center>28?'treble':'bass',octave_shift:center===41?1:center===15?-1:0})
function lineCost(parts,center,bars){
 if(!parts.length)return 0
 if(center<28&&parts.some(trebleOnly))return Infinity
 const shift=clefFor(center).octave_shift
 let cost=0,worst=0
 for(const p of parts){
  let sum=0
  for(const e of p.events){
   const n=7*Number(e[2].at(-1))+'CDEFGAB'.indexOf(e[2][0])
   const count=Math.max(0,Math.floor((Math.abs(n-center)-4)/2))
   // 一两条加线很常见，第六条起优先考虑重新分行。
   const price=[0,.1,.45,1.4,3.8,8,100,160][count]??260
   sum+=price
   worst=Math.max(worst,price)
  }
  cost+=sum/Math.max(1,p.events.length/bars)
  // 钟琴的少量极高音可用加线，不让整段同时出现的一提跟着移八度。
  if(shift>0&&p.events.some(e=>e[3]<72))cost+=bars*5
 }
 return cost+worst*.8+(shift?1.5+bars*1.1:0)
}
// 一行通常排一到两条线。上面三声部离低音很远、有延音要接续，或小号会落到
// 低音谱表时也比较三加一的排法。轮流接奏的乐器不算同时占用一个声部。
function lineOptions(lines,bars,size){
 if(size===1)return [{rows:lines,penalty:0}]
 const tracks=lines.flat(),result=[],links=pulseLinks(tracks,bars)
 // 音区交叉时也允许续奏者留下，换入者使用空出的声部。
 for(let mask=0;mask<1<<tracks.length;mask++){
  const rows=[[],[]]
  tracks.forEach((p,j)=>rows[(mask>>j)&1].push(p))
  const [top,bottom]=rows.map(list=>Math.max(...bars.map(b=>b.parts.filter(p=>list.some(t=>t.staff===p.staff)).length)))
  // 两条长音可作衬底，允许主旋律和应答从它们前面经过。
  if(top>4||bottom>3)continue
  if(top>3||bottom>2){
   const crowded=rows[top>3?0:1]
   const holds=b=>b.parts.filter(p=>crowded.some(t=>t.staff===p.staff)&&p.notes.length===1&&p.notes[0][1]===b.len)
   if(bars.some(b=>{
    const parts=b.parts.filter(p=>crowded.some(t=>t.staff===p.staff))
    const capacity=top>3?3:2
    return parts.length>capacity&&holds(b).length<2
   }))continue
  }
  let penalty=top===4||bottom===3?36+bars.length*2:top===3?22+bars.length*2:0
  if(top>=3&&bars.some(b=>b.parts.filter(p=>p.notes.length>=3&&rows[0].some(t=>t.staff===p.staff)).length>=3))penalty+=46
  if(top===3&&bars.some(b=>b.parts[0]?.lower&&b.parts[0].name==='双簧管'))penalty+=70
  for(const p of rows[0])for(const q of rows[1]){
   const inversion=q.score/q.dur-p.score/p.dur
   if(inversion>0)penalty+=3+inversion*1.4+Math.max(0,inversion-9)*6
  }
  for(const [p,q,weight]of links)if(rows[0].includes(p)!==rows[0].includes(q))penalty+=weight
  if(rows[0].length!==lines[0].length)penalty+=2
  result.push({rows,penalty})
 }
 return result
}
function transitionCost(prev,rows,centers,page){
 if(!prev.rows)return 0
 let cost=0
 for(const [i,list]of rows.entries()){
  const from=prev.centers[i],to=centers[i]
  if(from!==undefined&&!page){
   if(from!==to&&!list.length)return Infinity
   if((from>28)!==(to>28))cost+=38
   if(clefFor(from).octave_shift!==clefFor(to).octave_shift)cost+=5
  }
  for(const p of list){
   const j=prev.rows.findIndex(line=>line.some(t=>t.staff===p.staff))
   if(j<0||j===i&&from===to)continue
   const last=prev.rows[j].find(t=>t.staff===p.staff).events.at(-1),first=p.events[0]
   const gap=first[5]-last[6],leap=Math.abs(last[3]-first[3])
   // 延音线优先。短休止或顺阶接奏仍要留在原行，明显跳进才适当放宽。
   if((last[4]&2)&&(first[4]&1)&&!leap&&gap<4)cost+=1000
   const weight=(gap<50?1:gap<=420?.55:.08)*(leap>=10?.28:leap>=7?.6:1)
   if(j!==i)cost+=4+50*weight
   if(prev.centers[j]!==to)cost+=50*weight
  }
 }
 return cost
}
// 每种分行和谱号组合只保留累计代价最低的路径，最后从末句回溯。
function planLines(groups){
 let options=[{cost:0}]
 for(const {lines,bars,size,page}of groups){
  const next=[]
  for(const {rows,penalty}of lineOptions(lines,bars,size)){
   const costs=rows.map(ps=>[34,22,41,15].map(c=>[c,lineCost(ps,c,bars.length)]).filter(([,v])=>Number.isFinite(v)))
   for(const [u,a]of costs[0])for(const [l,b]of costs[1]||[[0,0]]){
    if(l>u)continue
    const centers=[u,l].slice(0,size)
    const base=a+b+penalty+(size===2&&u<28?1:0)+(l>28?1:0)
    let best
    for(const prev of options){
     const cost=prev.cost+base+transitionCost(prev,rows,centers,page)
     if(Number.isFinite(cost)&&(!best||cost<best.cost))best={prev,centers,rows,cost}
    }
    if(best)next.push(best)
   }
  }
  options=next
 }
 let chosen=options.reduce((a,b)=>a.cost<=b.cost?a:b)
 for(let i=groups.length-1;i>=0;i--){
  groups[i].lines=chosen.rows
  groups[i].clefs=chosen.centers.map(clefFor)
  if(groups[i].middle){
   groups[i].lines.splice(1,0,groups[i].middle)
   groups[i].clefs.splice(1,0,clefFor(34))
  }
  chosen=chosen.prev
 }
}
// 480 ticks 为一拍。四舍五入的七连音用原来的比例还原。
const durations={2880:'1d',1920:'1',1680:'2dd',1440:'2d',960:'2',720:'4d',480:'4',360:'8d',320:'4',240:'8',160:'8',120:'16',96:'16',80:'16',69:'16',60:'32',40:'32',34:'32'}
function toVoice(events,staff,tr,dir,clef){
 const fg=tr?.ink||'#9db2bf',beams=[],tuplets=[],groups=[]
 for(const e of events){
  const duration=durations[e.h]
  const heads=e.lower?[e.lower,e]:[e]
  const keys=heads.map(h=>h.rest?(clef.clef==='bass'?'d/3':'b/4'):h.pitch[0].toLowerCase()+'/'+h.pitch.at(-1))
  const style={fillStyle:e.rest?'#90a5b2':fg,strokeStyle:e.rest?'#90a5b2':fg}
  const n=new VF.StaveNote({...clef,octave_shift:e.rest?0:clef.octave_shift,keys,
    duration:duration+(e.rest?'r':''),auto_stem:!dir,stem_direction:dir||1})
  n.setStave(staff)
  n.setLedgerLineStyle({strokeStyle:'#839bad'})
  if(e.drum)strokes(n,e,style)
  if(dir&&!e.rest&&!e.flags&&e.h<1920)n.getStem()?.setExtension(-6)
  if(e.unison)e.defer=style
  else n.setStyle(style)
  heads.forEach((h,k)=>{
   if(h.accidental)n.addModifier(new VF.Accidental(h.accidental.replaceAll('♯','#').replaceAll('♭','b').replace('♮','n')),k)
  })
  for(let dot=0;dot<e.dots;dot++)VF.Dot.buildAndAttach([n],{all:true})
  e.vf=n
  const last=groups.at(-1),prev=last?.at(-1)
  if(!e.rest&&e.flags&&prev?.flags&&!prev.rest&&prev.tuplet===e.tuplet&&Math.floor(prev.t/480)===Math.floor(e.t/480))last.push(e)
  else groups.push([e])
 }
 for(const group of groups)if(group.length>1){
  const notes=group.map(e=>e.vf)
  beams.push(new VF.Beam(notes,!dir).setStyle({fillStyle:fg,strokeStyle:fg}))
 }
 for(let i=0;i<events.length;){
  const e=events[i++],num=e.tuplet
  if(!num)continue
  const list=[e.vf],span=e.h*num
  while(i<events.length&&events[i].tuplet===num&&events[i].t<e.t+span-4)list.push(events[i++].vf)
  tuplets.push(new VF.Tuplet(list,{num_notes:num,notes_occupied:num===3?2:4,
   ratioed:false,bracketed:!e.flags||!list[0].hasBeam(),location:dir||list[0].getStemDirection()}))
 }
 const voice=new VF.Voice().setMode(VF.Voice.Mode.SOFT).setStave(staff)
 voice.addTickables(events.map(e=>e.vf))
 return {voice,beams,tuplets,events}
}
// 一行内按八度共享临时记号。两个声部在同一个位置奏本位和变化音时，两边均明确标出。
function spell(lanes,fifths){
 const acc=new Map(),all=lanes.flatMap(v=>v.ev).flatMap(e=>e.lower?[e.lower,e]:[e]).filter(e=>!e.rest).sort((a,b)=>a.t-b.t)
 for(const e of all){
  const alt=e.pitch.slice(1,-1)
  const inKey=(fifths>0?sharp:flat).slice(0,Math.abs(fifths)).includes(e.pitch[0])?(fifths>0?'♯':'♭'):''
  e.unison=all.some(q=>q!==e&&q.t===e.t&&q.pitch===e.pitch&&q.h===e.h)
  const clash=all.some(q=>q.t===e.t&&q.step===e.step&&q.midi!==e.midi)
  if(clash||alt!==(acc.get(e.step)??inKey))e.accidental=alt||'♮'
  acc.set(e.step,clash?'again':alt)
 }
}
function assembleBar(b,row,x){
 if(row.drum)return drumMeasure(b,row,x)
 const stave=new VF.Stave(x,0,150).setBegBarType(VF.Barline.type.NONE)
 const {clef,id,change}=row.clefs.get(b)
 if(change)stave.addClef(clef.clef,'small')
 const lanes=[]
 for(const tr of row.parts.get(b)){
  const part=b.parts.find(p=>p.staff===tr.staff)
  if(!part)continue
  const ev=measureEvents({...b,notes:part.notes})
  // 同奏的两条木管线按实际音高写成和音，共用一条符梁、一个连音数。
  if(part.lower){
   const other=measureEvents({...b,notes:part.lower.notes})
   ev.forEach((e,k)=>{if(!e.rest)e.lower=other[k]})
  }
  lanes.push({tr,ev})
 }
 if(!lanes.length)lanes.push({ev:measureEvents({...b,notes:[]})})
 spell(lanes,b.fifths)
 const avg=l=>l.ev.filter(e=>!e.rest).reduce((s,e)=>s+e.step*e.h,0)/l.ev.filter(e=>!e.rest).reduce((s,e)=>s+e.h,0)
 if(lanes.length>1)lanes.sort((a,b)=>avg(b)-avg(a))
 const parts=lanes.map(({tr,ev},i)=>{
  const down=i===lanes.length-1||i>0&&ev.some(e=>e.lower)
  const dir=lanes.length===1?0:down?-1:1
  for(const e of ev)Object.assign(e,{tr,dir,bar:b})
  return toVoice(ev,stave,tr,dir,clef)
 })
 return {row,id,change,stave,parts,voices:parts.map(p=>p.voice)}
}
// 乐器名按持续声部占位，交接只改同一格内的透明度。前后两小节都在奏的乐器保留原位。
// 缩谱按音型显示同奏。只合并确实整小节齐奏或按固定八度加倍的乐器。
const families=[
 ['WW.',['长笛','短笛','双簧管','单簧管','巴松','英国管','低音单簧管'],'#91dfac'],
 ['Br.',['小号','高音小号','柔音号','圆号','长号','低音长号','大号'],'#ffb16a'],
 ['Str.',['第一小提琴','第二小提琴','中提琴','大提琴','低音提琴'],'#8abbfa']
]
function companion(bar,p){
 if(p.caption||p.notes.length<3||!p.doubling.length)return
 const other=name=>!bar.parts.some(q=>q.name===name)
 const same=p.doubling.filter(other)
 if(!same.length)return
 const all=new Set([...same,...(p.octaves||[]).map(q=>q[0]).filter(other)])
 for(const [name,list,color]of families){
  if(!list.includes(p.name)&&list.some(q=>same.includes(q))&&list.filter(q=>all.has(q)).length>=2)return {name,color}
 }
 const name=same[0]
 return {name:nick(name),color:partInks[name]||'#cfdade'}
}
function playerCues(host,spread){
 const label=host.legend=node('players')
 const roster=b=>b.drumPart?[...b.parts,b.drumPart]:b.parts
 const slots=Array.from({length:Math.max(...spread.map(b=>roster(b).length))},()=>{
  const box=node('player-slot');label.append(box);return {box}
 })
 const runs=[],names=new Map()
 for(const b of spread)for(const p of roster(b))names.set(p.staff,p.name)
 let prev=new Map()
 for(const bar of spread){
  const used=new Set(roster(bar).map(p=>prev.get(p.staff)?.slot)),next=new Map()
  for(const [i,p]of roster(bar).entries()){
   let run=prev.get(p.staff)
   if(run&&p.lower&&p.cues.some(([at,kind])=>kind==='enter'&&at===p.notes[0][5])){
    used.delete(run.slot);run=null
   }
   if(!run){
    const slot=prev.get(p.staff)?.slot||slots.find(s=>!used.has(s))
    used.add(slot)
    const first=p.notes[0][5],kind=p.cues.find(([at])=>at===first)?.[1],len=kind==='rise'?720:460
    // 同一格交接时，先让上一件乐器奏完。无缝交接就同拍换名。
    const from=Math.max(first-len,slot.last?.last??-Infinity)
    if(slot.last)slot.last.until=Math.min(slot.last.until,from)
    const tag=node('instrument'),ink=partInk(p)
    const same=[...names].filter(([s,n])=>n===p.name).map(([s])=>s).sort((a,b)=>a-b)
    const suffix=same.length>1?(p.name==='钢琴'?(p.staff===same[0]?' RH':' LH'):' '+(same.indexOf(p.staff)+1)):''
    const name=node('part-name',nick(p.caption||p.name)+suffix)
    tag.dataset.staff=p.staff;tag.style.setProperty('--part',ink)
    tag.append(name);slot.box.append(tag)
    run=slot.last={slot,tag,name,first,from,events:[],cues:[],leads:[],partners:[]}
    runs.push(run)
   }
   run.events.push(...p.notes);run.cues.push(...p.cues)
   const role=level(bar,p.staff)
   if(role==='solo'||role==='main')run.leads.push([p.notes[0][5],bar.b])
   if(role==='support'){
    const player=bar.parts.find(p=>level(bar,p.staff)==='solo')
    ;(run.support??=[]).push([player?.notes[0][5]??bar.a,bar.b])
   }
   const part=companion(bar,p)
   const tail=run.partners.at(-1)
   if(part&&tail?.name===part.name&&tail.end===bar.a){
    tail.end=bar.b;tail.count++
   }else if(part)run.partners.push({...part,start:p.notes[0][5],end:bar.b,count:1})
   run.tag.title=run.name.textContent
   run.last=p.notes.at(-1)[6]
   run.until=run.last+230
   next.set(p.staff,run)
  }
  prev=next
 }
 // 至少连续两小节才增列同奏名称。预留最长文字宽度，换人不挤动周围的乐器名。
 for(const run of runs){
  run.partners=run.partners.filter(q=>q.count>=2)
  if(!run.partners.length)continue
  const stack=node('companions')
  for(const q of run.partners){
   q.el=node('companion','＋'+q.name);q.el.style.color=q.color
   stack.append(q.el)
  }
  run.name.append(stack)
 }
 const ease=p=>p<=0?0:p>=1?1:p*p*(3-2*p)
 return (t,still)=>{
  for(const slot of slots)slot.presence=0
  for(const run of runs){
   const {tag,name,from,until,first}=run
   const active=still?t>=first&&t<run.last:t>=from&&t<until
   if(!active){
    if(run.active!==false){
     tag.style.visibility='hidden';tag.classList.remove('playing')
     tag.removeAttribute('data-cue');run.active=false
    }
    continue
   }
   if(!run.active){run.active=true;tag.style.visibility='visible'}
   for(const q of run.partners){
    const lit=t>=q.start&&t<q.end
    if(q.lit!==lit){q.lit=lit;q.el.style.opacity=lit?'1':'0'}
   }
   const playing=run.events.some(n=>n[5]<=t&&t<n[6])
   const pre=still||playing?1:run.events.reduce((w,n)=>Math.max(w,ease(1-(n[5]-t)/400)*ease(1-(t-n[6])/200)),0)
   const lead=run.leads.some(([a,b])=>t>=a&&t<b)
   tag.classList.toggle('playing',playing)
   let dx=0,dy=0,lift=0,amount=1
   const cue=!still&&run.cues.find(([at,kind])=>t>=at-(kind==='rise'?720:460)&&t<at+(kind==='rise'?820:380))
   if(cue){
    const [at,kind]=cue,rise=kind==='rise'
    const x=ease((t-at)/Math.max(1,Math.min(at-from,rise?720:460))+1)
    lift=x*(1-ease((t-at)/(rise?820:380)))
    if(rise)dy=first===at?4*(1-x)-2.8*lift:-2.8*lift
    else dx=16*(1-x)
    if(tag.dataset.cue!==kind)tag.dataset.cue=kind
   }else if(tag.dataset.cue)tag.removeAttribute('data-cue')
   if(!still){
    const fadeIn=t>=first?1:ease((t-from)/(first-from))
    const fadeOut=t<=run.last?1:ease((until-t)/(until-run.last))
    amount=fadeIn*fadeOut
   }
   run.slot.presence=Math.max(run.slot.presence,still?1:(t>=first?1:smooth((t-from+70)/Math.min(330,first-from+70)))*(t<=run.last?1:smooth((until-t+40)/210)))
   if(run.support?.some(([a,b])=>t>=a&&t<b))amount*=.64
   tag.style.opacity=(amount*(playing?(lead?1:.94):.40+.26*pre)).toFixed(3)
   name.style.transform='translate('+dx.toFixed(2)+'px,'+dy.toFixed(2)+'px)'
  }
  if(label.isConnected){
   if(!label.metrics){
    const gap=parseFloat(getComputedStyle(label).columnGap)
    label.metrics=slots.map(s=>s.box.offsetWidth+gap)
   }
   const empty=slots.map((s,i)=>label.metrics[i]*(1-s.presence))
   let delta=empty.reduce((a,b)=>a+b,0)/2
   label.previousElementSibling.style.transform='translateX('+delta+'px)'
   slots.forEach((s,i)=>{
    s.box.style.transform=s.presence?'translateX('+(delta-empty[i]/2)+'px)':''
    delta-=empty[i]
   })
  }
 }
}

// 只在最初的几拍独立铺开小军鼓，其余小节与旋律共用横向时间轴。
function drumLine(x){
 return new VF.Stave(x,0,150).setBegBarType(VF.Barline.type.NONE).setEndBarType(VF.Barline.type.NONE)
  .setConfigForLines([0,1,2,3,4].map(i=>({visible:i===2})))
}
function drumMeasure(b,row,x){
 const stave=drumLine(x),tr=b.drumPart
 if(!tr)return {row,stave,parts:[],voices:[],blank:true}
 const ev=measureEvents({...b,notes:tr.notes})
 for(const e of ev){
  e.tr=tr;e.dir=1;e.bar=b
  if(!e.rest)e.drum=b.drum.hits.find(h=>h[0]===e.t)
 }
 const group=toVoice(ev,stave,tr,1,{clef:'percussion',octave_shift:0})
 return {row,stave,parts:[group],voices:[group.voice]}
}
function strokes(n,e,style){
 const [,,,,graces,roll,accent]=e.drum
 if(graces){
  const small=Array.from({length:graces},()=>new VF.GraceNote({keys:['b/4'],duration:'16',slash:true}).setStyle(style))
  n.addModifier(new VF.GraceNoteGroup(small,false).beamNotes(),0)
 }
 if(roll)n.addModifier(new VF.Tremolo(Math.max(1,Math.log2(roll/4)-e.flags)),0)
 if(accent)n.addModifier(new VF.Articulation('a>').setPosition(VF.Modifier.Position.BELOW),0)
}
function addOctaves(row,measures,idx){
 // 谱头一律使用普通谱号。逐段画八度线，文字随左侧边缘停靠，结束处有回钩。
 row.octaves=[]
 if(row.drum)return
 let span
 for(const m of measures){
  const amount=row.clefs.get(m.bar).clef.octave_shift,line=m.lines[idx]
  if(!amount||!line.parts.some(p=>p.events.some(e=>!e.rest))){span=null;continue}
  if(!span||span.amount!==amount){
   span={amount,lines:[]};row.octaves.push(span)
  }
  span.lines.push(line)
 }
 for(const span of row.octaves){
  const {lines,amount}=span
  const notes=lines.flatMap(l=>l.parts.flatMap(p=>p.events.filter(e=>!e.rest)))
  span.x=Math.min(...notes.map(e=>e.vf.getAbsoluteX()))-6
  span.end=Math.max(...notes.map(e=>e.vf.getAbsoluteX()+e.vf.getXShift()+19),span.x+36)
  span.at=Math.min(...notes.map(e=>e.start))
  span.notes=notes
  const high=amount===1
  const y=high?Math.min(...lines.map(l=>l.top))-14:Math.max(...lines.map(l=>l.bottom))+14
  const group=span.g=svgEl('g',{class:'ottava','data-shift':amount,transform:'translate(0 '+y+')'})
  span.label=svgEl('text',{class:'oct-label',y:6,stroke:'none'})
  span.label.textContent=high?'8va':'8vb'
  span.path=svgEl('path',{'stroke-dasharray':'6 4'})
  group.append(span.label,span.path,svgEl('path',{d:'M'+span.end+' 0v'+(high?8:-8)}))
  row.strip.append(group)
  for(const l of lines)if(high)l.top=y-10;else l.bottom=y+9
 }
}
function octaveAt(row,edge,t){
 for(const span of row.octaves){
  span.g.style.opacity=Math.max(...span.notes.map(e=>e.reveal?.alpha||0))
  const x=Math.min(span.end-32,Math.max(span.x,edge+3))
  if(x!==span.last){
   span.label.setAttribute('x',x)
   span.path.setAttribute('d','M'+(x+31)+' 0H'+span.end)
   span.last=x
  }
 }
}
function level(b,s){
 const solo=d.solos.find(([lo,hi,staff])=>lo<=b.m&&b.m<=hi&&b.parts.some(p=>p.staff===staff))
 if(solo){
  if(s===solo[2])return 'solo'
  const part=b.parts.find(p=>p.staff===s)
  if(part&&/^双簧管/.test(part.name)&&part.notes.length>=3)return 'answer'
  return 'support'
 }
 if(b.staff===s||b.drumPart?.staff===s&&!b.parts.length)return 'main'
 return 'inner'
}
// 整张谱只排一次。只有已经在奏的线才预告后面的音，初次进入时连同符梁、延音线一起显出。
function stageVoices(rows,measures,defs,maskId,cursor){
 const groups=[]
 for(const [idx,row]of rows.entries()){
  const states=new Map(),runs=[]
  row.runs=runs
  row.fold=svgEl('clipPath',{id:maskId+'-expand-'+idx})
  row.window=svgEl('rect',{x:-10,width:measures.at(-1).end+20})
  row.fold.append(row.window);defs.append(row.fold)
  for(const m of measures){
   const line=m.lines[idx]
   if(line.blank)continue
   const events=[]
   for(const p of line.parts){
    const sounded=p.events.filter(e=>!e.rest)
    if(!sounded.length){p.g.style.display='none';continue}
    const first=sounded[0],s=first.tr.staff,prior=states.get(s)
    const onset=(!prior||first.cue==='enter'||first.start-prior.stop>1450)?first.start:prior.onset
    states.set(s,{onset,stop:sounded.at(-1).stop})
    const group={onset,pieces:[p.g],lead:first.cue==='rise'?460:310}
    for(const e of sounded){
     e.reveal=group
     if(e.ties)group.pieces.push(...e.ties)
     events.push(e)
    }
    const feature=m.bar.parts[0]
    if(feature?.lower&&s!==feature.staff&&sounded.length===1)group.accent=[feature.notes[0][5],feature.notes.at(-1)[6]]
    // 独奏者尚在休止时，先让正在奏的声部保持原亮度。
    if(p.g.classList.contains('support')){
     const player=m.bar.parts.find(p=>level(m.bar,p.staff)==='solo')
     if(player&&player.notes[0][5]>m.bar.a)group.wait=player.notes[0][5]
    }
    groups.push(group)
   }
   if(!events.length)continue
   const start=Math.min(...events.map(e=>e.start)),end=Math.max(...events.map(e=>e.stop))
   const prev=runs.at(-1)
   if(prev&&start<=prev.end+5000)prev.end=Math.max(prev.end,end)
   else runs.push({start,end})

  }
 }
 const first=Math.min(...rows.map(r=>r.runs[0]?.start??Infinity))
 return (t,still)=>{
  for(const group of groups){
   let alpha=still?+(t>=group.onset):smooth(1+(t-group.onset)/group.lead)
   if(group.wait)alpha*=1+1.12*(still?+(t<group.wait):smooth((group.wait-t)/240))
   if(group.accent){
    const [a,b]=group.accent
    const focus=still?+(t>=a&&t<b):smooth(1+(t-a)/190)*smooth(1+(b-t)/350)
    alpha*=1-.48*focus
   }
   if(group.alpha===alpha)continue
   group.alpha=alpha
   for(const g of group.pieces){
    g.style.visibility=alpha?'':'hidden'
    g.style.setProperty('--reveal',alpha.toFixed(3))
   }
  }
  // 只在新的音区首次加入时逐行展开。已有谱行固定，后续休止只改变墨色。
  const anchor=rows.find(r=>r.runs[0]?.start===first)||rows[0]
  let y0=anchor.y+30,y1=anchor.y+89
  for(const row of rows){
   const active=row.runs.reduce((v,{start,end})=>Math.max(v,still?+(t>=start&&t<end):
    smooth((t-start+620)/620)*smooth((end+760-t)/710)),0)
   const at=row.runs[0]?.start??Infinity
   const open=!row.runs.length?0:row.drum?active:at-first<1950?1:still?+(t>=at):smooth((t-at+1750)/1340)
   const show=row.drum?active:Math.max(active,open*.38)
   row.g.style.opacity=show.toFixed(3)
   row.g.style.visibility=show?'visible':'hidden'
   if(open>0&&open<1&&!row.drum){
    // 在固定坐标内揭开五条线，不移动或缩放任何音符、谱号。
    row.g.setAttribute('clip-path','url(#'+row.fold.id+')')
    const above=row.y<anchor.y
    row.window.setAttribute('y',above?88-154*open:-300)
    row.window.setAttribute('height',above?500:330+154*open)
   }else row.g.removeAttribute('clip-path')
   const y=anchor.y+open*(row.y-anchor.y)
   y0=Math.min(y0,y+30);y1=Math.max(y1,y+89)
  }
  cursor.setAttribute('y',Number.isFinite(y0)?y0:0)
  cursor.setAttribute('height',Math.max(0,y1-y0))
 }
}
// 以唱段而非单句判断前景。短气口只把上一句交给下一句，原谱继续在背后滚动。
let vocalRuns=[],paper,quiet=matchMedia('(prefers-reduced-motion: reduce)')
const smooth=v=>v<=0?0:v>=1?1:v*v*(3-2*v)
function planForeground(){
 vocalRuns=[]
 for(const l of [...pages].sort((a,b)=>early.get(a)-early.get(b))){
  const a=early.get(l),b=holdTo.get(l),last=vocalRuns.at(-1)
  if(!last||a-last.b>3000){vocalRuns.push({a,b,tail:l});continue}
  if(a>last.b){
   const handoff=Math.round(last.b+Math.min(600,(a-last.b)*.4))
   holdTo.set(last.tail,handoff)
   for(const r of pages)if(early.get(r)===a)early.set(r,handoff)
  }
  if(last.b<b){last.b=b;last.tail=l}
 }
 displayRuns=lingeringPages(vocalRuns)
 for(const page of pages)for(const l of page.source||[]){
  early.set(l,early.get(page));holdTo.set(l,holdTo.get(page))
 }
}
// 小节、音高、扫色用原时钟。只推迟画面交接，长音时值含同音延音线。
let displayRuns=[]
function lingeringPages(runs){
 const display=runs.map(({a,b})=>({a,b}))
 const events=[...d.staffMusic,...d.backing].flatMap(b=>b.parts.flatMap(p=>p.notes.map(n=>({
  start:instrumentTime(n[5],0),stop:instrumentTime(n[6],0),duration:n[6]-(tiedSpan.get(n)?.start??n[5])
 }))))
 const attacks=events.map(n=>n.start).concat(d.snare.flatMap(b=>b.hits.map(n=>instrumentTime(n[2],0)))).sort((a,b)=>a-b)
 // 进唱前若乐器尚在延音，保留谱面到句尾附近，同时给人声至少 760 ms 预读。
 for(const r of display){
  const first=Math.min(...pages.filter(l=>early.get(l)===r.a).map(l=>l.start_ms))
  const tail=Math.max(r.a,...events.filter(n=>n.duration>=500&&n.start<=r.a&&n.stop>r.a-240).map(n=>n.stop+240))
  const at=Math.round(Math.min(first-760,tail))
  if(at-r.a<120)continue
  for(const l of pages)if(early.get(l)>=r.a&&early.get(l)<at)early.set(l,at)
  r.a=at
 }
 // 两人合成一句收尾。持续对唱不插空屏，短气口、无音高的对白和紧接的新起拍不延后。
 for(const end of new Set(pages.map(l=>l.end_ms))){
  if(pages.some(l=>l.start_ms<end&&l.end_ms>end))continue
  const closing=pages.filter(l=>l.end_ms===end)
  const duration=Math.max(...closing.map(l=>{
   const n=notes[l.notes.at(-1)]
   return n.midi==null?0:end-(tiedSpan.get(n)?.start??n.start_ms)
  }))
  if(duration<420)continue
  const r=display.find(q=>q.a<end&&end<=q.b)
  if(!r)continue
  const old=Math.max(...closing.map(l=>holdTo.get(l)))
  const next=Math.min(d.duration_ms,...pages.filter(l=>l.start_ms>=end).map(l=>l.start_ms))
  const leave=end+Math.min(900,175+duration*.25)
  const between=next>r.b
  const attack=between?(attacks.find(t=>t>=end-55)??Infinity):Infinity
  const until=Math.round(Math.min(leave,next-680,attack-90))
  if(until-old<90)continue
  for(const l of closing)holdTo.set(l,until)
  if(between)r.b=Math.max(r.b,until)
  else for(const l of pages)if(l.start_ms>=next&&early.get(l)<until)early.set(l,until)
 }
 return display
}
// 每幅只在末音之后确有空隙时留谱。若新谱从下一拍连续演奏，按原拍换谱。
function scoreReleases(host){
 const spans=[]
 const groups=[...new Set(host.spreads.values())]
 // 录音末段 50 ms 窗的衰减终点（整轨毫秒），避开结尾的数字静音。
 const fadeEnds=[0,255150,480850,504786,591351,646000,524450]
 for(const [i,group]of groups.entries()){
  const bar=group.at(-1),from=bar.b,next=groups[i+1]
  if(next&&next[0].a===from)continue
  const tails=bar.parts.flatMap(p=>p.notes.map(n=>{
   const span=tiedSpan.get(n)||{start:n[5],stop:n[6]}
   return span.stop+releaseTime(span)
  }))
  if(!tails.length)continue
  const limit=next?next[0].a-330:d.duration_ms
  const stop=next?Math.max(...tails):Math.max(from,instrumentTime(fadeEnds[d.id]))
  const until=Math.min(stop,limit)
  if(until-from<110)continue
  spans.push({bar,from,until,fade:until-Math.min(740,(until-from)*.68)})
 }
 return spans
}

function preparePaper(){
 planInks()
 const layer=$('paper')
 layer.replaceChildren()
 paper=node('sheet')
 layer.append(paper)
 paper.music=[...d.staffMusic,...d.backing].sort((a,b)=>a.a-b.a)
 paper.spreads=planSpreads(paper.music)
 paper.releases=scoreReleases(paper)
}
// 校时表仅作用于跟谱时钟。谱面毫秒与录音毫秒互转，不改人声、音频和原始对齐数据。
function instrumentTime(t,source=1){
 const knots=d.staffClock
 if(!knots?.length)return t
 let lo=0,hi=knots.length-1
 while(lo+1<hi){
  const mid=(lo+hi)>>1
  if(knots[mid][source]<=t)lo=mid
  else hi=mid
 }
 const a=knots[lo],b=knots[hi],to=1-source
 const value=a[to]+(t-a[source])*(b[to]-a[to])/(b[source]-a[source])
 // 在整毫秒边界上消去往返插值产生的浮点尾差。
 return Math.abs(value-Math.round(value))<1e-7?Math.round(value):value
}
function mixScore(ensemble,phase,t,changed){
 const beat=instrumentTime(t)
 const layer=$('paper')
 if(!prefs.staff||!ensemble&&!prefs.backing){
  paper.id='';layer.hidden=true
  if(ensemble)ensemble.replaceChildren()
  return
 }
 layer.hidden=false
 const vocal=!ensemble
 if(changed){
  const slot=$('staff-slot')
  if(slot){
   const view=$('viewport').getBoundingClientRect(),r=slot.getBoundingClientRect()
   paper.home=r.top+r.height/2-view.top
   paper.fit=r.height/layer.clientHeight
  }
  layer.classList.toggle('behind',vocal)
  paper.id=vocal?'accompaniment':'staff'
 }
 const tail=paper.releases.find(q=>beat>=q.from&&beat<q.until)
 const bar=tail?.bar||paper.music.find(v=>v.a<=beat&&beat<v.b)||(beat<paper.music[0]?.a&&paper.music[0]?.m===1?paper.music[0]:null)
 paper.style.opacity=tail&&!quiet.matches?String(1-smooth((beat-tail.fade)/(tail.until-tail.fade))):''
 // 长休止无逐小节锚点时，器乐独显先铺下一幅空谱，不编造音头或小节。
 const ahead=!bar&&!vocalText()?paper.music.find(b=>b.a>beat&&paper.spreads.has(b)):null
 const legend=renderStaff(paper,bar||ahead,beat)
 if(ensemble){
  if(ahead&&beat<ahead.a-460)orchestraAt(ensemble,'Bar '+ahead.m+'　'+nick(ahead.parts[0]?.caption||ahead.parts[0]?.name||ahead.name),beat,null)
  else orchestraAt(ensemble,phase,beat,legend)
 }
 const run=vocalText()&&prefs.backing&&displayRuns.find(q=>t>=q.a-620&&t<q.b+820)
 let mix=vocal?1:0
 if(run&&!quiet.matches){
  const into=smooth((t-run.a+620)/1260),out=smooth((t-run.b+280)/1100)
  mix=into*(1-out)
  if(ensemble)ensemble.style.opacity=Math.min(1,smooth((run.a-t)/490)+smooth((t-run.b)/510))
 }else if(ensemble)ensemble.style.opacity=1
 const h=$('viewport').clientHeight
 const home=paper.home??h*.38,mid=(h-$('pitch').offsetHeight)/2
 const y=home+(mid-home)*mix
 layer.style.top=y+'px'
 layer.style.transform='translateY(-50%) scale('+((paper.fit??1)*(1-.06*mix))+')'
 layer.style.opacity=(1-.79*mix).toFixed(3)
 layer.style.setProperty('--wash',mix.toFixed(3))
}

function makeScore(host,spread){
 const fifths=spread[0].fifths,rows=systems(spread)
 host.classList.toggle('drums-only',rows.length===1&&!!rows[0].drum)
 const vf=new VF.Renderer(host,VF.Renderer.Backends.SVG),ctx=vf.getContext()
 const svg=host.querySelector('svg')
 svg.setAttribute('role','img')
 svg.setAttribute('aria-label',[...new Set(spread.flatMap(b=>b.parts.map(t=>nick(t.caption||t.name))))].join('、')+(rows.at(-1).drum?' '+nick(spread.find(b=>b.drumPart).drumPart.name):'')+'　Bars '+spread[0].m+'–'+spread.at(-1).m)
 const ink='#d9e6ef',rules={strokeStyle:'#718b9d',fillStyle:'#718b9d'}
 ctx.setFillStyle(ink);ctx.setStrokeStyle(ink)
 const defs=svgEl('defs');svg.append(defs)
 let left=0
 for(const row of rows)for(const head of row.heads.values()){
  head.stave=row.drum?drumLine(1).addClef('percussion'):new VF.Stave(1,0,150).setEndBarType(VF.Barline.type.NONE)
   .addClef(head.clef).addKeySignature(keyNames[fifths+7])
  left=Math.max(left,Math.ceil(head.stave.getNoteStartX())+2)
 }
 let right=left
 const measures=[]
 for(const bar of spread){
  const lines=rows.map(row=>assembleBar(bar,row,right))
  const voices=lines.flatMap(r=>r.voices)
  const fmt=new VF.Formatter()
  for(const line of lines)if(line.voices.length)fmt.joinVoices(line.voices)
  const count=new Set([...bar.parts,bar.drumPart].filter(Boolean).flatMap(p=>p.notes.map(n=>n[0]))).size
  // 在库计算的最小间距上留出呼吸。长音小节不会被拉满整行。
  const min=fmt.preCalculateMinTotalWidth(voices)
  const start=Math.max(...lines.map(line=>line.stave.getNoteStartX()))
  const parallel=!!bar.parts[0]?.lower
  const room=Math.ceil(Math.max(87,62+count*18,min+20+count*(parallel?12:4)))
  const width=room+Math.max(0,start-right-5)
  for(const line of lines)line.stave.setWidth(width).setNoteStartX(start)
  fmt.format(voices,room-19,{context:ctx})
  // 夹在两条不相交的弦乐长音之间，短句第一拍与弦乐音头对齐。
  if(parallel)for(const line of lines)for(const p of line.parts)for(const e of p.events){
   if(e.lower)e.vf.setXShift(0)
  }
  measures.push({bar,lines,x:right,start,end:right+width,times:new Map()})
  right+=width
 }
 const maskId='window-'+d.id+'-'+spread[0].m
 const clip=svgEl('clipPath',{id:maskId})
 const aperture=svgEl('rect',{x:left,y:-500,width:right+100,height:1500})
 clip.append(aperture);defs.append(clip)
 let bottom=0
 const notes=[],marks=[]
 for(const [idx,row]of rows.entries()){
  const g=ctx.openGroup('system')
  row.g=g
  g.classList.add(row.drum?'drum-row':'staff-row')
  row.changes=[]
  for(const head of row.heads.values()){
   const key=head.g=ctx.openGroup('header')
   key.dataset.fifths=fifths;key.dataset.clef=head.clef
   key.style.visibility='hidden'
   head.stave.setWidth(left-1).setStyle(rules).setContext(ctx).draw()
   ctx.closeGroup()
  }
  const windowGroup=ctx.openGroup('viewport')
  windowGroup.setAttribute('clip-path','url(#'+maskId+')')
  row.strip=ctx.openGroup('scroll')
  if(row.drum)row.changes.push([left,row.heads.get('drum').g])
  for(const m of measures){
   if(m.lines[idx].blank)continue
   m.lines[idx].bundle=ctx.openGroup('measure')
   const {stave,parts,id,change}=m.lines[idx]
   if(!row.changes.length||change)row.changes.push([change?m.start-4:left,row.heads.get(id).g])
   stave.setStyle(rules).setContext(ctx).draw()
   if(row.drum)row.strip.append(svgEl('path',{d:'M'+m.end+' 53v14',stroke:'#718b9d','stroke-width':1.25}))
   const sounding=[]
   for(const p of parts){
    // 同音两声部留到制谱库完成避让后再上色，允许同音同值共用符头。
    for(const e of p.events)if(e.defer)e.vf.setStyle(e.defer)
    // VexFlow 为交叉声部避让时可能单独翻转符干，使已连梁的音又多出符尾。
    for(const beam of p.beams)for(const n of beam.getNotes()){
     if(!n.hasBeam())n.setStemDirection(beam.getStemDirection()).setBeam(beam)
    }
    const actor=p.events[0].tr
    const role=level(m.bar,actor?.staff)
    p.g=ctx.openGroup('voice-layer')
    p.g.classList.add('ensemble-voice',role)
    if(actor){p.g.dataset.part=actor.staff;p.g.style.color=actor.ink}
    p.g.dataset.m=m.bar.m
    p.voice.draw(ctx,stave)
    // 符梁和连音数与所辖音群一起变暗，休止符不抢拍位。
    // 同一行两声部的连音拍位完全相同时共用连音数，符头和符干仍能独立着色。
    const shared=parts.length===2&&p===parts[1]&&p.tuplets.length&&
     p.events.length===parts[0].events.length&&p.events.every((e,j)=>{
      const q=parts[0].events[j]
      return e.t===q.t&&e.h===q.h&&e.rest===q.rest&&e.start===q.start
     })
    for(const mark of [...p.beams,...(shared?[]:p.tuplets)]){
     const segment=ctx.openGroup('score-mark')
     mark.setContext(ctx).draw()
     ctx.closeGroup()
     const group=p.events.filter(e=>!e.rest&&(mark.getNotes?.()||mark.notes).includes(e.vf))
     if(group.length)marks.push({g:segment,start:group[0].start,stop:group.at(-1).stop})
    }
    for(const e of p.events){
     const x=e.vf.getAbsoluteX()+6
     // 取导出时的实际音头，同拍的休止符只用于补齐没有音符的拍位。
     if(!m.times.has(e.t)||!e.rest)m.times.set(e.t,[Math.round(e.start),x])
     if(e.rest){e.vf.getSVGElement()?.classList.add('score-rest');continue}
     const group=e.vf.getSVGElement()
     const tt=svgEl('title')
     const orig=row.drum?m.bar.drumPart:m.bar.parts.find(p=>p.staff===e.tr.staff)
     if(e.lower)Object.assign(group.dataset,{lowerPitch:e.lower.pitch,lowerStaff:orig.lower.staff,lowerAccidental:e.lower.accidental||''})
     tt.textContent=[nick(e.tr.name),...orig.doubling.map(nick),...(orig.octaves||[]).map(([name,oct])=>nick(name)+(oct>0?'↑':'↓').repeat(Math.abs(oct)))].join('、')+'　'+(e.lower?e.lower.pitch+' ＋ ':'')+e.pitch+' · '+fmt(instrumentTime(e.start,0),true)
     if(row.drum){
      const [,,,,grace,roll,accent]=e.drum
      tt.textContent=[nick(orig.name),grace?'Double grace':'',roll?'Roll':'',accent?'Accent':'',fmt(instrumentTime(e.start,0),true)].filter(Boolean).join(' · ')
      Object.assign(group.dataset,{ms:e.start,tick:e.t,bar:m.bar.m,staff:e.tr.staff,grace,roll,accent,x})
      group.append(tt);group.classList.add(orig.name==='鼓组'?'kit-hit':'snare-hit')
      e.g=group;notes.push(e);row.events.push(e);continue
     }
     group.append(tt);group.classList.add('score-note')
     group.dataset.clef=row.clefs.get(m.bar).clef.clef
     group.dataset.octave=row.clefs.get(m.bar).clef.octave_shift
     Object.assign(group.dataset,{ms:e.start,staff:e.tr.staff,pitch:e.pitch,x,accidental:e.accidental||'',tick:e.t,bar:m.bar.m})
     e.g=group
     e.cue=orig.cues.find(([at])=>at===e.start)?.[1]
     if(e.cue)group.dataset.cue=e.cue
     if(e.span)Object.assign(group.dataset,{from:e.span.start,until:e.span.stop})
     const other=sounding.find(q=>q.t===e.t&&q.tr!==e.tr&&q.pitch===e.pitch&&q.h===e.h)
     if(other&&Math.abs(other.vf.getXShift()-e.vf.getXShift())<1){
      const id='mix-'+m.bar.m+'-'+e.tr.staff+'-'+e.t
      const grad=svgEl('linearGradient',{id,x1:'0%',x2:'0%',y1:'0%',y2:'100%'})
      for(const color of [other.tr.ink,e.tr.ink])grad.append(svgEl('stop',{offset:'.5','stop-color':color}))
      defs.append(grad)
      for(const el of group.querySelectorAll('.vf-notehead path'))el.style.fill='url(#'+id+')'
     }
     notes.push(e);sounding.push(e);row.events.push(e)
    }
    ctx.closeGroup()
   }
   // 绘制次序与音区无关。交叉时先画背景，再画应答与主句。
   for(const role of ['answer','main','solo'])for(const p of parts){
    if(p.g.classList.contains(role))p.g.parentNode.append(p.g)
   }
   ctx.closeGroup()
  }
  for(const staff of new Set(row.events.map(e=>e.tr.staff))){
   const seq=row.events.filter(e=>e.tr.staff===staff)
   for(const [j,e] of seq.entries()){
    if(!e.tie)continue
    const tie=(a,b)=>{
     const indices=e.lower?[0,1]:[0]
     const t=new VF.StaveTie({first_note:a?.vf,last_note:b?.vf,first_indices:indices,last_indices:indices})
     if(e.dir)t.setDirection(-e.dir)
     const arc=ctx.openGroup('tie-layer')
     arc.classList.add('ensemble-voice',level(e.bar,staff))
     const span=e.span||e
     marks.push({g:arc,start:span.start,stop:span.stop,tie:true})
     Object.assign(arc.dataset,{from:span.start,until:span.stop,staff})
     ;(e.ties??=[]).push(arc)
     t.setStyle({fillStyle:e.tr.ink,strokeStyle:e.tr.ink}).setContext(ctx).draw()
     ctx.closeGroup()
    }
    const last=seq[j-1]
    if(e.tie&1&&e.t===0&&(!last||last.midi!==e.midi||Math.abs(last.stop-e.start)>=4))tie(null,e)
    if(e.tie&2){
     const n=seq[j+1]
     if(n&&(n.tie&1)&&n.midi===e.midi&&Math.abs(e.stop-n.start)<4)tie(e,n)
     else if(e.t+e.h>=e.bar.len-1)tie(e,null)
    }
   }
  }
  ctx.closeGroup();ctx.closeGroup();ctx.closeGroup()
  for(const m of measures){
   const line=m.lines[idx]
   if(line.blank)continue
   const box=line.bundle.getBBox()
   line.top=box.y;line.bottom=box.y+box.height
  }
  addOctaves(row,measures,idx)
  const bbox=g.getBBox()
  row.y=idx?rows[idx-1].y+Math.max(row.drum?66:92,...measures.map(m=>{
   const lower=m.lines[idx],upper=m.lines[idx-1]
   return lower.blank?0:Math.ceil(upper.bottom-lower.top+12)
  })):0
  g.setAttribute('transform','translate(0 '+row.y+')')
  bottom=Math.max(bottom,row.y+bbox.y+bbox.height)
 }
 // 滚动由录音绝对时间决定。暂停、跳转和循环均能直接恢复到同一位置。
 const top=Math.min(...rows.map(row=>row.y+row.g.getBBox().y))-5
 const h=bottom-top+10,scale=Math.min(1,(host.clientHeight||170)/h)
 const width=Math.min(right+3,(host.clientWidth||850)/scale)
 svg.setAttribute('viewBox',[0,top,width,h].join(' '))
 svg.style.width=Math.floor(width*scale)+'px'
 const y=rows[0].heads.values().next().value.stave.getYForLine(0)-9
 const cursor=svgEl('rect',{class:'cursor',y,width:1.8,height:rows.at(-1).y+58,rx:.9})
 svg.insertBefore(cursor,rows[0].g)
 const points=[]
 for(const m of measures){
  for(const [,point] of [...m.times].sort((a,b)=>a[0]-b[0]))points.push(point)
 }
 points.push([spread.at(-1).b,right])
 const still=matchMedia('(prefers-reduced-motion: reduce)')
 const animate=playerCues(host,spread)
 const stage=stageVoices(rows,measures,defs,maskId,cursor)
 const pageMarks=[left]
 let line=left
 for(const m of measures){
  if(m.end-line>width-left&&m.x>line){pageMarks.push(m.x);line=m.x}
 }
 function position(t){
  let i=0,end=points.length-1
  while(i+1<end){
   const mid=(i+end)>>1
   if(points[mid][0]<=t)i=mid
   else end=mid
  }
  const [a,x]=points[i],[b,nextX]=points[i+1]
  return x+(nextX-x)*Math.max(0,Math.min(1,(t-a)/Math.max(1,b-a)))
 }
 // 先按拍位算出理想位移，再用两侧各约一小节的余弦窗平滑。连停靠两端一起处理，
 // 避免进入密集音群时突然起步。按绝对时间查表，跳转、循环和暂停都不会累积误差。
 const origin=spread[0].a,step=32,radius=52,maxShift=Math.max(0,right+3-width)
 const target=left+(width-left)*.35
 const count=Math.ceil((spread.at(-1).b-origin)/step)+1
 const weights=Array.from({length:radius*2+1},(_,i)=>(1-Math.cos(Math.PI*i/radius))/(2*radius))
 const raw=Array.from({length:count+2*radius},(_,i)=>
  Math.max(0,Math.min(maxShift,position(origin+(i-radius)*step)-target)))
 const path=Array.from({length:count},(_,i)=>weights.reduce((sum,w,k)=>sum+w*raw[i+k],0))
 function follow(t,pos){
  const u=Math.max(0,Math.min(count-1,(t-origin)/step)),j=Math.min(count-2,Math.floor(u))
  const x=path[j]+(path[j+1]-path[j])*(u-j)
  // 极窄窗口仍须给当前符头和左侧谱号各留出空间。
  return Math.max(0,Math.min(maxShift,pos-left-10,Math.max(x,pos-width+14)))
 }
 return t=>{
  const pos=position(t)
  const shift=still.matches?Math.min(maxShift,Math.max(0,(pageMarks.findLast(v=>v<=pos)||left)-left,pos-width+14)):follow(t,pos)
  for(const row of rows){
   row.strip.setAttribute('transform','translate('+(-shift)+' 0)')
   const key=row.changes.findLast(([x])=>x<=left+shift)[1]
   if(row.key!==key){
    if(row.key){row.key.style.visibility='hidden';row.key.classList.remove('signature')}
    key.style.visibility='visible';key.classList.add(row.drum?'drum-key':'signature');row.key=key
   }
  }
  cursor.setAttribute('x',pos-shift-.9)
  cursor.style.visibility=t<points[0][0]||t>=spread.at(-1).b?'hidden':'visible'
  // 让首音沿用声部颜色，进入利落、浮出稍缓。亮度只作用于音符，不改变边界和拍位。
  for(const e of notes){
   const state=noteLight(t,e)
   if(state!==e.state){
    e.state=state
    for(const name of ['sounding','recent','played','upcoming'])e.g.classList.toggle(name,state===name)
   }
   const active=state==='sounding'
   if(active||state==='recent'){
    const light=lightLevel(e,t,state).toFixed(2)
    if(light!==e.light){e.g.style.setProperty('--light',light);e.light=light}
   }
   if(active||e.cue||e.gain){
    let gain=active?1.04+.15*(1-smooth((t-(e.span||e).start-290)/510)):1
    if(e.cue&&!still.matches&&!e.span){
     const rise=e.cue==='rise',dt=t-e.start
     gain+=.09*smooth(1+dt/(rise?520:150))*(1-smooth(dt/(rise?560:280)))
    }
    const value=gain>1?'brightness('+gain.toFixed(2)+')':''
    if(value!==(e.gain||'')){e.g.style.filter=value;e.gain=value}
   }
  }
  for(const mark of marks){
   const after=t-mark.stop
   const level=mark.tie?(t<mark.start?.34:lightLevel(mark,t,after<0?'sounding':'recent')):
    t<mark.start?.49:after<0?.85:.16+.4*(1-smooth(after/420))
   const value=level.toFixed(2)
   if(mark.state===value)continue
   mark.state=value;mark.g.style.setProperty('--mark',value)
  }
  stage(t,still.matches)
  for(const row of rows)octaveAt(row,left+shift,t)
  animate(t,still.matches)
 }
}
function renderStaff(host,bar,t){
 if(!host.spreads)host.spreads=planSpreads()
 const spread=host.spreads.get(bar)||null
 if(host.page!==spread){
  host.page=spread;host.replaceChildren();host.legend=null
  host.update=spread?makeScore(host,spread):null
 }
 host.update?.(t)
 return host.legend
}
function orchestraAt(ensemble,phase,t,legend){
 const bar=d.staffMusic.find(v=>v.a<=t&&t<v.b)||(t<d.staffMusic[0]?.a&&d.staffMusic[0].m===1?d.staffMusic[0]:null)
 const plain=[phase,bar?.name&&nick(bar.name)].filter(Boolean).join('　·　')
 if(legend){
  if(ensemble.lastElementChild!==legend){
   ensemble.replaceChildren(node('phase',phase),legend)
   ensemble.classList.add('has-parts')
   paper.update(t)
   const total=legend.scrollWidth+ensemble.firstElementChild.offsetWidth+(phase?14:0)
   ensemble.style.setProperty('--fit',Math.min(1,(ensemble.parentNode.clientWidth-4)/total))
  }
 }else if(ensemble.textContent!==plain){
  ensemble.classList.remove('has-parts')
  ensemble.textContent=plain
 }
}
