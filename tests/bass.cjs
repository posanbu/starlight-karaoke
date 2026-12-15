// Verify the actual SVG, on both the singing screen and the instruments-only screen.
const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')
const { resolve } = require('node:path')
const entry = pathToFileURL(resolve(__dirname, '../docs/index.html')).href + '#sss51'
;(async () => {
  const browser = await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--disable-background-networking']})
  try {
    const page = await browser.newPage({viewport:{width:375,height:812},isMobile:true,hasTouch:true})
    const errors = []
    page.on('pageerror', err => errors.push(err.message))
    await page.goto(entry)
    await page.waitForFunction(() => typeof d !== 'undefined' && d.id === 6 && el.readyState >= 2)
    for (let i=1; i<=6; i++) {
      await page.evaluate(i=>{stop();choose(i);el.muted=true},i)
      await page.waitForFunction(()=>el.readyState>=2&&!el.seeking)
      const result = await page.evaluate(() => {
        let checked=0, missing=[]
        const bars=[...d.backing,...d.staffMusic].sort((a,b)=>a.a-b.a)
        for (const staffOnly of [false,true]) {
          applyPreferences({...defaults, lyrics:!staffOnly, numbers:!staffOnly})
          if(staffOnly && vocalText())throw Error('Vocal display still on')
          for (const bar of bars) {
            const part=bar.parts.find(p=>p.bass)
            if(!part)continue
            const first=part.notes[0]
            const t=instrumentTime((first[5]+first[6])/2,0)
            jump(t)
            const nodes=Array.from(document.querySelectorAll('#paper .score-note[data-bar="'+bar.m+'"][data-staff="'+part.staff+'"]'))
            const bad=part.notes.filter(n=>!nodes.some(v=>+v.dataset.tick===n[0]&&v.dataset.pitch===n[2]&&+v.dataset.ms===n[5]))
            if (bad.length || $('paper').hidden || $('paper').style.opacity==='0') missing.push([bar.m,part.staff,nodes.length,bad.length])
            checked+=part.notes.length
          }
        }
        return {checked,missing}
      })
      console.log(i,result.checked,result.missing.length,result.missing.slice(0,5))
      assert.ok(result.checked)
      assert.deepEqual(result.missing.slice(0,3),[])
    }
    assert.deepEqual(errors,[])
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
