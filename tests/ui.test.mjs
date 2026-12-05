import test from 'node:test';import assert from 'node:assert/strict';
import {safeURL,escapeHTML,matchPaper,rate,dateLabel} from '../assets/ui.mjs';
test('external URLs reject executable and credential-bearing addresses',()=>{for(const u of ['javascript:alert(1)','http://a.test','https://u:p@a.test'])assert.equal(safeURL(u),null);assert.equal(safeURL('https://example.org'),'https://example.org/')});
test('all rendered data characters are escaped',()=>assert.equal(escapeHTML('<script>"&'),'&lt;script&gt;&quot;&amp;'));
test('paper filters compose and normalize fullwidth text',()=>{const p={title:'Robot VLA',conference:'corl',year:2025,tags:['机器人操作']};assert.ok(matchPaper(p,{q:'ＶＬＡ robot',year:'2025',conference:'corl'}));assert.ok(!matchPaper(p,{conference:'cvpr'}));assert.ok(matchPaper(p,{q:'机器人操作'}))});
test('count-based rates take priority and missing data stays null',()=>{assert.equal(rate({accepted:30,submitted:100,rate:32}),30);assert.equal(rate({}),null)});
test('date-only never gains a clock; exact timestamps convert zones',()=>{assert.equal(dateLabel({paperDay:'2026-11-16'},'paper','UTC','en'),'2026-11-16 (date only)');assert.notEqual(dateLabel({paper:'2026-11-16T23:59:00-12:00'},'paper','UTC'),dateLabel({paper:'2026-11-16T23:59:00-12:00'},'paper','Asia/Shanghai'))});
