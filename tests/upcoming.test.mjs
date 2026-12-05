import test from 'node:test';import assert from 'node:assert/strict';
import {upcomingConferences,submissionStage,selectedSchedule,scheduleClosed,schedulePhase,stageCountdown} from '../assets/public.mjs';
const base=Date.parse('2026-12-05T00:00:00Z'),at=h=>base+h*3600000,iso=h=>new Date(at(h)).toISOString();
const make=(id,a,p,audience='registered')=>({id,name:id,editions:[{year:2027,announcement:'cfp',verification:'verified',entryKey:'abstract',abstract:iso(a),paper:iso(p),paperAudience:audience}]});
const rss=make('rss',1,3,'invited'),acl=make('acl',2,4);
test('two distinct conferences interleave abstract and full-paper deadlines',()=>{
 for(const [h,ids] of [[0,['rss','acl']],[1,['acl','rss']],[2,['rss','acl']],[3,['acl']],[4,[]]])assert.deepEqual(upcomingConferences([rss,acl],at(h)).map(s=>s.id),ids);
 const r=upcomingConferences([rss,acl],at(2))[0];assert.equal(submissionStage(r,at(2)).audience,'invited');assert.equal(submissionStage(r,at(2)).key,'paper');assert.deepEqual(stageCountdown(r,at(2)),{days:0,hours:1,minutes:0});
});
test('a registered full-paper window remains visible and is only closed at its own deadline',()=>{
 const e=acl.editions[0];assert.equal(scheduleClosed(e,at(2)),false);assert.equal(schedulePhase(e,at(2)),'followup');assert.equal(scheduleClosed(e,at(4)),true);
 assert.equal(submissionStage({...e,cameraReady:iso(10),commitment:iso(8)},at(5)),null);
});
test('top two deduplicate series and do not replace an unfinished edition with next year',()=>{
 const next={...rss.editions[0],year:2028,abstract:iso(10),paper:iso(20)};
 const s={...rss,editions:[next,...rss.editions]};assert.equal(selectedSchedule(s,at(2)).year,2027);assert.equal(selectedSchedule(s,at(4)).year,2028);
 assert.deepEqual(upcomingConferences([s,acl,make('third',5,8)],at(0)).map(s=>s.id),['rss','acl']);
});
test('unverified, rolling, commitment and ungrounded invited deadlines cannot enter the top two',()=>{
 const bad=[{...rss.editions[0],verification:'failed'},{...rss.editions[0],announcement:'meeting'},{...rss.editions[0],submissionProcess:'rolling-journal'},{...rss.editions[0],abstract:null},{...rss.editions[0],entryKey:'paper',paperAudience:'invited'}];
 assert.deepEqual(upcomingConferences(bad.map((e,i)=>({id:String(i),name:String(i),editions:[e]})),at(0)),[]);
});
test('date-only follow-up stays open through its uncertainty window without a countdown',()=>{
 const e={...rss.editions[0],paper:null,paperDay:'2026-12-06'};
 assert.equal(schedulePhase(e,Date.parse('2026-12-07T11:00Z')),'followup');assert.equal(stageCountdown(e,Date.parse('2026-12-06T12:00Z')),null);assert.equal(scheduleClosed(e,Date.parse('2026-12-07T12:01Z')),true);
 assert.equal(schedulePhase({...e,paperDay:null},at(2)),'pending');
});

test('a known expired full-paper cutoff remains closed even if the original registration date is unknown',()=>{const e={...rss.editions[0],entryKey:null,abstract:null};assert.equal(scheduleClosed(e,at(4)),true);assert.equal(scheduleClosed(e,at(2)),false);assert.equal(submissionStage(e,at(2)),null)});
