const {chromium}=require('playwright');const assert=require('node:assert/strict');const fs=require('node:fs');
(async()=>{const browser=await chromium.launch({channel:'chrome',headless:true});try{
 const p=await browser.newPage({viewport:{width:1360,height:900}});const errors=[];p.on('pageerror',e=>errors.push(String(e)));
 const base=process.env.SITE_URL||'http://127.0.0.1:4173/';const origin=Date.parse('2026-12-05T00:00:00Z');
 const catalog=JSON.parse(fs.readFileSync('data/catalog.json'));catalog.series=catalog.series.filter(s=>['cvpr','acl'].includes(s.id));
 for(const s of catalog.series){const offset=s.id==='cvpr'?1:2;s.editions=[{year:2027,announcement:'cfp',verification:'verified',entryKey:'abstract',paperAudience:'registered',abstract:new Date(origin+offset*3600000).toISOString(),paper:new Date(origin+(offset+2)*3600000).toISOString(),source:'https://example.org/',zone:'UTC',zoneLabel:'UTC'}]}
 await p.route('**/data/catalog.json',r=>r.fulfill({json:catalog}));
 await p.addInitScript(({origin})=>{window.__stageNow=origin;Date.now=()=>window.__stageNow},{origin});
 await p.goto(base);await p.locator('.upcoming-card').first().waitFor();
 const ids=()=>p.locator('[data-upcoming]').evaluateAll(ns=>ns.map(n=>n.dataset.upcoming));
 assert.deepEqual(await ids(),['cvpr','acl']);assert.equal(await p.locator('#hero [data-deadline=abstract]').count(),2);assert.equal(await p.locator('#hero [data-deadline=paper]').count(),2);
 await p.locator('#submission-filter').selectOption('active');
 for(const [h,expected] of [[1,['acl','cvpr']],[2,['cvpr','acl']],[3,['acl']],[4,[]]]){
  await p.evaluate(time=>window.__stageNow=time,origin+h*3600000);await p.locator('#zone').selectOption(h%2?'UTC':'Asia/Shanghai');assert.deepEqual(await ids(),expected);
  assert.equal(await p.locator('#cards .card').count(),h<3?2:h===3?1:0);
  if(h===1){assert.equal(await p.locator('[data-upcoming=cvpr]').getAttribute('data-stage'),'paper');assert.match(await p.locator('[data-upcoming=cvpr]').innerText(),/仅已注册/);assert.equal(await p.locator('[data-upcoming=cvpr] .is-next').getAttribute('data-deadline'),'paper');}
 }
 await p.evaluate(time=>window.__stageNow=time,origin+3600000);await p.locator('#zone').selectOption('official');await p.setViewportSize({width:390,height:844});assert.equal(await p.locator('.upcoming-card').count(),2);assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await p.screenshot({path:'work/two-stages-mobile.png',fullPage:true});
 await p.locator('#language').click();assert.match(await p.locator('[data-upcoming=cvpr]').innerText(),/Registered submissions only/);assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await p.locator('#theme').click();assert.deepEqual(errors,[]);console.log('PASS synthetic chronological RSS/ACL-style interleaving, both dates, registered-only labels, full-paper visibility with hide-closed, mobile and English')
 }finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
