const {chromium}=require('playwright');const assert=require('node:assert/strict');const fs=require('node:fs');
(async()=>{const browser=await chromium.launch({channel:'chrome',headless:true});try{
const p=await browser.newPage({viewport:{width:1360,height:1100}});const base=process.env.SITE_URL||'http://127.0.0.1:4173/';const errors=[];p.on('pageerror',e=>errors.push(String(e)));
await p.goto(base+'?lang=zh&hide=1');await p.locator('.card').first().waitFor();assert.equal(await p.locator('#submission-filter').inputValue(),'active');assert.equal(await p.locator('.card.is-closed').count(),0);
await p.locator('#submission-filter').selectOption('first');assert.equal(new URL(p.url()).searchParams.get('status'),'first');assert.equal(new URL(p.url()).searchParams.has('hide'),false);
const expected=await p.evaluate(async()=>{const [{series},D]=await Promise.all([fetch('data/catalog.json').then(r=>r.json()),import('./assets/decision.mjs')]);return series.filter(s=>D.firstEdition(s)).map(s=>s.id).sort()});
assert.deepEqual((await p.locator('.card').evaluateAll(ns=>ns.map(n=>n.dataset.series))).sort(),expected);
assert.ok((await p.locator('[data-upcoming]').evaluateAll(ns=>ns.map(n=>n.dataset.upcoming))).every(id=>expected.includes(id)));
await p.reload();await p.locator('.card').first().waitFor();assert.equal(await p.locator('#submission-filter').inputValue(),'first');
await p.screenshot({path:'work/first-submissions-zh.png',fullPage:true});
await p.locator('#submission-filter').selectOption('all');await p.locator('#compare-toggle').click();
for(const id of ['cvpr','rss','iros'])await p.locator('[data-compare-pick='+id+']').check();
assert.equal(await p.locator('[data-compare-pick=acl]').isDisabled(),true);assert.equal(await p.locator('#open-comparison').isEnabled(),true);
await p.locator('#query').fill('CVPR');assert.equal(await p.locator('.card').count(),1);assert.equal(await p.locator('.comparison-picks button').count(),3);
await p.locator('#open-comparison').click();assert.equal(await p.locator('#comparison-dialog').evaluate(d=>d.open),true);assert.equal(await p.locator('.comparison-table thead th').count(),4);assert.match(await p.locator('#comparison-dialog').innerText(),/最近可用录用率/);
await p.locator('#comparison-dialog').screenshot({path:'work/conference-comparison-zh.png'});
await p.keyboard.press('Escape');await p.waitForFunction(()=>!new URL(location.href).searchParams.has('view'));assert.equal(new URL(p.url()).searchParams.has('view'),false);assert.equal(await p.locator('#compare-toggle').evaluate(n=>n===document.activeElement),true);
await p.locator('#open-comparison').click();await p.reload();await p.locator('#comparison-dialog[open]').waitFor();assert.equal(new URL(p.url()).searchParams.get('q'),'CVPR');
await p.locator('#compare-language').click();await p.locator('#comparison-dialog[open]').waitFor();assert.match(await p.locator('#comparison-dialog').innerText(),/First-submission eligibility/);assert.equal(new URL(p.url()).searchParams.get('view'),'compare');
await p.locator('#compare-theme').click();assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');await p.locator('#comparison-dialog').screenshot({path:'work/conference-comparison-en-dark.png'});
await p.setViewportSize({width:390,height:844});await p.reload();await p.locator('#comparison-dialog[open]').waitFor();assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));assert.ok(await p.locator('.comparison-table-wrap').evaluate(n=>n.scrollWidth>n.clientWidth));await p.screenshot({path:'work/conference-comparison-mobile.png'});
await p.locator('#close-comparison').click();await p.locator('[data-remove-compare=rss]').click();await p.locator('#open-comparison').click();assert.equal(await p.locator('.comparison-table thead th').count(),3);await p.locator('#close-comparison').click();await p.locator('[data-remove-compare=iros]').click();assert.equal(await p.locator('#open-comparison').isDisabled(),true);await p.locator('#exit-comparison').click();assert.equal(await p.locator('[data-compare-pick]').count(),0);
await p.goto(base+'?compare=bad,cvpr,cvpr,rss,iros,acl&view=compare&lang=en');await p.locator('#comparison-dialog[open]').waitFor();assert.equal(new URL(p.url()).searchParams.get('compare'),'cvpr,rss,iros');
// Advance synthetic time across abstract cutoff; hero and cards must both disappear.
const c=JSON.parse(fs.readFileSync('data/catalog.json'));c.series=c.series.filter(s=>['cvpr','acl','rss'].includes(s.id));const origin=Date.parse('2026-12-06T00:00:00Z');
for(const s of c.series)s.editions=[{year:2027,announcement:'cfp',verification:'verified',entryKey:'abstract',paperAudience:s.id==='rss'?'invited':'registered',abstract:new Date(origin+3600000).toISOString(),paper:new Date(origin+86400000).toISOString(),zone:'UTC'}];
await p.route('**/data/catalog.json',r=>r.fulfill({json:c}));await p.addInitScript(({origin})=>{window.__now=origin;Date.now=()=>window.__now},{origin});await p.goto(base+'?status=first&lang=zh');await p.locator('.card').first().waitFor();assert.equal(await p.locator('.card').count(),3);await p.evaluate(n=>window.__now=n,origin+3600000);await p.locator('#zone').selectOption('UTC');assert.equal(await p.locator('.card').count(),0);assert.equal(await p.locator('[data-upcoming]').count(),0);assert.match(await p.locator('#cards').innerText(),/暂无已核实且可首次投稿/);
assert.deepEqual(errors,[]);console.log('PASS real and synthetic first-entry filter, date cutoff consistency, legacy links, compare 2–3 selection, cross-filter persistence, share reload, Escape/focus, languages, dark mode and mobile horizontal table');
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
