import test from 'node:test';import assert from 'node:assert/strict';
import {nearestDeadline} from '../assets/public.mjs';
const now=Date.parse('2026-12-05T00:00:00Z');
const row=(id,day,extra={})=>({id,name:id,editions:[{year:2027,verification:'verified',announcement:'cfp',entryKey:'paper',paperAudience:'all',paper:day,...extra}]});
test('public hero chooses nearest verified first-submission date',()=>assert.equal(nearestDeadline([row('later','2027-02-01T00:00:00Z'),row('next','2026-12-06T00:00:00Z')],now).id,'next'));
test('unknown, meeting-only, closed and invited-only stages never take the hero',()=>assert.equal(nearestDeadline([row('unknown','2026-12-06T00:00:00Z',{verification:'notlisted'}),row('meeting','2026-12-06T00:00:00Z',{announcement:'meeting'}),row('closed','2026-11-01T00:00:00Z'),row('invited','2026-12-06T00:00:00Z',{paperAudience:'invited'})],now),null));
test('mandatory abstract closes first entry even when paper remains open',()=>assert.equal(nearestDeadline([row('registered','2026-12-20T00:00:00Z',{entryKey:'abstract',abstract:'2026-12-01T00:00:00Z',paperAudience:'registered'})],now),null));

test('RSS extended abstract closes at AoE boundary; invited paper never replaces it',()=>{const rss=row('rss','2027-04-16T23:59:00-12:00',{entryKey:'abstract',abstract:'2026-12-04T23:59:00-12:00',paperAudience:'invited'});const next=row('ijcai','2027-01-04T23:59:00-12:00');assert.equal(nearestDeadline([rss,next],Date.parse('2026-12-05T11:58:00Z')).id,'rss');assert.equal(nearestDeadline([rss,next],Date.parse('2026-12-05T12:00:00Z')).id,'ijcai')});
