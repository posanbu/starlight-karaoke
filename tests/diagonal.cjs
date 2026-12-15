// Chrome mobile emulation. Capture the same note cells during playback and scrubbing.
const {chromium}=require('playwright')
const assert=require('node:assert/strict')
const {resolve}=require('node:path')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs')
const dir=resolve(__dirname,'../build/diagonal')
fs.mkdirSync(dir,{recursive:true})
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--disable-background-networking']})
 try{
  for(const width of [375,320]){
   const p=await browser.newPage({viewport:{width,height:812},deviceScaleFactor:2,isMobile:true,hasTouch:true,reducedMotion:width===320?'reduce':'no-preference'})
   const errors=[]
   p.on('pageerror',e=>errors.push(e.message))
   await p.goto(pathToFileURL(resolve(__dirname,'../docs/index.html')).href+'#sss51')
   await p.waitForFunction(()=>typeof d!=='undefined'&&d.id===6&&el.readyState>=2)
   for(const [id,at,segment] of [[6,234020,'SSS104'],[3,287680,'MEDAL199']]){
    await p.evaluate(([id,t,curve])=>{
     stop();if(d.id!==id)choose(id)
     applyPreferences({...defaults,curve})
     el.muted=true;jump(t)
    },[id,at-590,width===375])
    await p.waitForFunction(()=>!el.seeking&&el.readyState>=2)
    await p.evaluate(()=>{
     const box=$('lyrics'),digits=[...box.querySelectorAll('.degreePair>.pivotNote')]
     window.positionCheck=()=>{
      const elements=[...box.querySelectorAll('.degreePair>.pivotNote')]
      return {same:elements.length===digits.length&&elements.every((n,i)=>n===digits[i]),
       geometry:digits.flatMap(n=>{const r=n.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}),
       switched:box.classList.contains('switched'),count:box.querySelectorAll('.newMain').length,
       header:box.querySelector('.nextKey')?.textContent,clock:time,
       scales:digits.map(n=>new DOMMatrix(getComputedStyle(n).transform).a)}
     }
    })
    const baseline=await p.evaluate(()=>positionCheck())
    console.log(segment,'preview ms',await p.evaluate(t=>{const q=modulations.find(v=>v.at===t);return [q.from,q.at,q.until]},at))
    const check=r=>{
     assert.ok(r.same,'remounted '+segment)
     assert.equal(r.switched,r.clock>=at)
     assert(r.header.startsWith(r.switched?'✓ New':'Next'))
     assert.equal(r.count>0,r.switched)
     assert(r.geometry.length>0)
     assert(r.geometry.every((x,i)=>Math.abs(x-baseline.geometry[i])<.1),'moved '+segment)
     for(let i=0;i<r.scales.length;i+=2){
      assert.equal(r.scales[i]>r.scales[i+1],r.scales[i]===1)
      assert(r.geometry[i*2]<r.geometry[i*2+2]&&r.geometry[i*2+1]<r.geometry[i*2+3])
     }
    }
    check(baseline)
    // Scrub forward, back and directly to the downbeat with the same range-input handler.
    for(const dt of [-210,0,1050,10,-5,0,120,-550]){
     const r=await p.evaluate(t=>{
      const s=$('seek');s.value=t;s.dispatchEvent(new Event('input'));s.dispatchEvent(new Event('change'));return positionCheck()
     },at+dt)
     assert.equal(r.clock,at+dt)
     check(r)
     if(dt===0)assert(r.count<r.scales.length/2)
     if(width===375&&[-210,0,1050].includes(dt))await p.locator('.stage').screenshot({path:resolve(dir,segment+'-'+(dt<0?'before':dt?'after':'beat')+'.png')})
    }
    await p.waitForFunction(()=>!el.seeking&&el.readyState>=2)
    await p.evaluate(()=>{
     window.samples=[]
     function read(){if(!el.paused)samples.push(positionCheck());window.captureFrame=requestAnimationFrame(read)}
     read()
    })
    await p.click('#go')
    await p.waitForFunction(t=>time>=t,at+550,{timeout:6000})
    const samples=await p.evaluate(()=>{stop();cancelAnimationFrame(captureFrame);return samples})
    assert(samples.some(r=>r.clock<at)&&samples.some(r=>r.clock>at))
    samples.forEach(check)
    assert(samples.every((r,i)=>!i||r.clock>=samples[i-1].clock))
    console.log(segment,width,baseline.geometry.length/4,'cells',samples.length,'frames, fixed anchors')
    // Exercise the native range input too. Its full-track resolution is roughly 1–2 s/px.
    const client=await p.context().newCDPSession(p)
    const [left,y,run,max]=await p.evaluate(()=>{
     const el=$('seek'),r=el.getBoundingClientRect()
     return [r.left+8,r.top+r.height/2,r.width-16,+el.max]
    })
    const move=async(type,t)=>client.send('Input.dispatchTouchEvent',{type,
     touchPoints:type==='touchEnd'?[]:[{x:left+run*t/max,y}]})
    await move('touchStart',at-65000)
    await move('touchMove',at-29000)
    await p.evaluate(()=>{window.dragNodes=null})
    for(const dt of [-900,900,-900]){
     await move('touchMove',at+dt)
     await p.waitForFunction(t=>Math.abs(time-t)<500,at+dt,{timeout:2000})
     const r=await p.evaluate(()=>({t:time,active:$('lyrics').classList.contains('switched'),preview:!!document.querySelector('.degreePair')}))
     assert.equal(r.active,dt>0)
     assert(r.preview)
     assert(await p.evaluate(()=>{
      const nodes=[...document.querySelectorAll('.degreePair>.pivotNote')]
      if(!dragNodes)window.dragNodes=nodes
      return nodes.length>0&&nodes.length===dragNodes.length&&nodes.every((n,i)=>n===dragNodes[i])
     }))
    }
    await move('touchEnd')
    await client.detach()
    // MEDAL immediately previews m.201 until 294000. Check the gap before m.203.
    await p.evaluate(t=>jump(t),id===3?294150:at+3600)
    assert.equal(await p.locator('.degreePair').count(),0)
   }
   assert.deepEqual(errors,[]);await p.close()
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
