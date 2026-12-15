// Run from a fresh Chrome profile. Only local files are opened.
const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')
const { resolve } = require('node:path')
const entry = pathToFileURL(resolve(__dirname, '../docs/index.html')).href + '#sss51'
;(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--disable-background-networking','--disable-component-update','--no-first-run','--disable-sync']})
try{
 for(const mobile of [false,true]){
  const ctx=await browser.newContext({viewport:mobile?{width:375,height:812}:{width:1280,height:820},isMobile:mobile,hasTouch:mobile})
  const p=await ctx.newPage(),errors=[];p.on('pageerror',err=>errors.push(err.message));p.setDefaultTimeout(10000)
  const act=sel=>mobile?p.tap(sel):p.click(sel)
  await p.goto(entry)
  const ready=()=>p.waitForFunction(()=>typeof d!=='undefined'&&d.id===6&&el.readyState>=2)
  await ready()
  const state=()=>p.locator('#options input').evaluateAll(els=>els.filter(v=>v.checked).map(v=>v.name))
  assert.equal(await p.evaluate(()=>localStorage.getItem(prefKey)),null)
  const keys=await state(); assert.equal(keys.length,11)
  assert(await p.locator('#relation').isVisible());assert(await p.locator('#roll').isVisible())
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1))
  await act('#settings')
  for (let name of keys){
    const button='#options input[name="'+name+'"]'
    await act(button);assert(!(await state()).includes(name));await act(button);assert.deepEqual(await state(),keys)
  }
  for(let name of ['names','intervals','curve'])await act('#options input[name="'+name+'"]')
  await p.reload();await ready();assert.deepEqual(await state(),keys.filter(n=>!['names','intervals','curve'].includes(n)))
  await act('#settings');await act('#defaults');assert.deepEqual(await state(),keys);await p.reload();await ready();assert.deepEqual(await state(),keys)
  assert.deepEqual(errors,[]);console.log('PASS',mobile?'mobile':'desktop',keys.join(','),'toggle / reload / defaults')
  await ctx.close()
 }
const ctx=await browser.newContext({viewport:{width:375,height:812},isMobile:true,hasTouch:true})
const p=await ctx.newPage(),errors=[];p.on('pageerror',err=>{console.error(err.message);errors.push(err.message)});p.setDefaultTimeout(6000)
await p.goto(entry)
await p.waitForFunction(()=>typeof d!=='undefined'&&d.id===6&&el.readyState>=2)
const ev=async (id,at,curve=true)=>{
 await p.evaluate(([i,t,curve])=>{stop();if(d.id!==i)choose(i);applyPreferences({...defaults,curve});el.muted=true;jump(t)},[id,at,curve])
 await p.waitForFunction(()=>!el.seeking&&el.readyState>=2)
 return p.evaluate(()=>({text:document.querySelector('.bridge')?.textContent,tonic:$('tonicName').textContent,
  labels:[...document.querySelectorAll('.now .degreePair')].map(e=>e.title),
  xy:[...document.querySelectorAll('.degreePair')].map(e=>[e.getBoundingClientRect().x+e.offsetWidth/2,e.closest('.cell').querySelector('.kana').getBoundingClientRect().y]),
  after:$('after').textContent,phase:$('lyrics').style.getPropertyValue('--old-y')}))
}
for(const curve of [true,false]){
 const a=await ev(6,233450,curve), b=await ev(6,234058,curve), c=await ev(6,235130,curve)
 assert(a.text.startsWith('Next Gm'));assert(a.tonic.includes('G3'));assert(b.tonic.includes('B♭3'));assert(parseFloat(b.phase)>0&&parseFloat(b.phase)<100);assert(b.text.startsWith('✓ New'))
 assert.equal(a.xy.length,22)
 for(const arr of [b.xy,c.xy])for(let k=0;k<22;k++)for(let j=0;j<2;j++)assert(Math.abs(a.xy[k][j]-arr[k][j])<=.6)
 console.log('SSS',curve,a.labels,c.labels,a.xy.length,a.phase,b.phase,c.phase)
 assert(a.labels.join(' ').includes('C4 · Old 4 / New 2')&&c.labels.join(' ').includes('Old ♭3'))
 assert(a.after.startsWith('Next'))
 const x=await ev(3,377650,curve)
 assert(await p.evaluate(()=>{const legend=$('ensemble');return !legend||getComputedStyle(legend).opacity==='0'}))
 const y=await ev(3,380400,curve),z=await ev(3,381340,curve)
 assert(x.text.includes('F4 = Old 2 → New 7')&&x.text.includes('D♭4 = 5'))
 assert(y.text.includes('D♭3 = Old ♭7 → New 5'));assert(z.labels.join(' ').includes('D♭4'))
 console.log('MEDAL',curve,x.text,y.text,z.labels)
 assert(!(await ev(6,62410,curve)).text.includes('New'))
}
await p.emulateMedia({reducedMotion:'reduce'})
assert.equal((await ev(6,234019)).phase,'0%')
assert.equal((await ev(6,234020)).phase,'100%')
await p.emulateMedia({reducedMotion:'no-preference'})
for(let [id,start,at,end] of [[6,231450,234020,235220],[3,376940,379120,381400]]){
 await ev(id,start)
 await p.evaluate(()=>{window.reads=[];let f=()=>{if(!el.paused)reads.push([time,$('tonicName').textContent,document.querySelector('.bridge')?.textContent,$('lyrics').classList.contains('switched'),document.querySelectorAll('.now .degreePair').length,parseFloat($('lyrics').style.getPropertyValue('--old-y'))]);if(reads.length<640)window.watch=requestAnimationFrame(f)};f()})
 await p.click('#go')
 await p.waitForFunction(end=>time>end,end,{timeout:12000})
 const frames=await p.evaluate(()=>{stop();cancelAnimationFrame(watch);return reads})
 assert(frames.length>0)
 const around=frames.filter(f=>f[0]>=at-500&&f[0]<at+1500)
 assert(around.every(([t,,text,sw])=>sw===(t>=at)&&text.startsWith(sw?'✓ New':'Next')))
 assert(frames.at(-1)[4]>0)
 // Slow hosts can skip animation frames. Check the intermediate position separately.
 assert(around.some(f=>!f[3])&&around.some(f=>f[3]))
 console.log('replay',id,frames.length,'frames, before/after',around.findLast(f=>f[0]<at)?.[0],around.find(f=>f[0]>=at)?.[0])
}
await ev(6,233450);await p.evaluate(()=>applyPreferences({changes:false}));assert.equal(await p.locator('.degreePair,.bridge').count(),0)
for(let i=1;i<=6;i++){
 await p.evaluate(id=>{choose(id);applyPreferences(defaults)},i)
 await p.waitForFunction(()=>el.readyState>=2&&!el.seeking)
 assert(await p.evaluate(()=>entrances.length===Object.keys(leadIns[d.id]).length))
}
assert.deepEqual(errors,[]);console.log('PASS')
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
