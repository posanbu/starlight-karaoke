// All trumpet, low string, piano, horn and other lines through actual layout.
const {chromium}=require('playwright')
const {resolve}=require('node:path')
const {pathToFileURL}=require('node:url')
const assert = require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--disable-background-networking']})
 try{
  for(const mobile of [true,false]){
   const page=await browser.newPage({viewport:mobile?{width:375,height:812}:{width:1280,height:820},isMobile:mobile,hasTouch:mobile})
   const errors=[]
   page.on('pageerror',e=>errors.push(e.message))
   await page.goto(pathToFileURL(resolve(__dirname,'../docs/index.html')).href+'#j183')
   await page.waitForFunction(()=>typeof d!=='undefined'&&d.id===2&&el.readyState>=2)
   const result=await page.evaluate(()=>{
    stop(); el.muted=true
    applyPreferences({...defaults,lyrics:false,numbers:false})
    const all=[...d.staffMusic,...d.backing].sort((a,b)=>a.a-b.a)
    let count=0,missing=[],brass=0
    for(const b of all){
     if(!b.parts.length)continue
     jump(instrumentTime((b.a+b.b)/2,0))
     if(b.parts.some(p=>p.staff>=6&&p.staff<=12))brass++
     const nodes=[...document.querySelectorAll('#paper .score-note[data-bar="'+b.m+'"]')]
     for(const p of b.parts)for(const n of p.notes){
      count++
      if(!nodes.some(x=>+x.dataset.staff===p.staff&&+x.dataset.tick===n[0]&&x.dataset.pitch===n[2]))missing.push([b.m,p.staff,n[0]])
     }
    }
    return {count,brass,missing}
   })
   console.log(mobile?'mobile':'desktop',result.count,result.brass,result.missing.length,errors.slice(0,2))
   assert.deepEqual(result.missing.slice(0,3),[])
   assert(result.brass>100)
   await page.evaluate(()=>{jump(394050);el.play()})
   await page.waitForFunction(()=>el.currentTime>394.65)
   await page.evaluate(()=>stop())
   assert(await page.locator('#paper .score-note[data-bar="186"][data-staff="6"]').count())
   for(const t of [387940,390150,394780,403240,418920,163520,206470,253100]){
    await page.evaluate(t=>jump(t),t)
    await page.waitForFunction(()=>!el.seeking)
    if(t===253100)assert.equal(await page.locator("#paper .kit-hit[data-bar=\"115\"]").count(),6)
    if(process.env.SHOTS&&mobile)await page.screenshot({path:resolve(process.env.SHOTS,'j'+t+'.png')})
   }
   assert.deepEqual(errors,[])
   await page.close()
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
