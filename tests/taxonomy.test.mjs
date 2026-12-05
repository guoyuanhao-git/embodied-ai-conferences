import test from 'node:test';import assert from 'node:assert/strict';import {readFileSync} from 'node:fs';
import {filterSeries,normalizeScope,availableCategories} from '../assets/taxonomy.mjs';
import {nearestDeadline} from '../assets/public.mjs';
const taxonomy=JSON.parse(readFileSync(new URL('../data/taxonomy.json',import.meta.url))),{series}=JSON.parse(readFileSync(new URL('../data/catalog.json',import.meta.url)));
const ids=filter=>filterSeries(series,taxonomy,filter).map(s=>s.id);
test('research domains overlap without duplicate conferences and have clear boundaries',()=>{
 const embodied=ids({domain:'embodied'}),foundation=ids({domain:'foundation'});
 assert.ok(embodied.includes('corl'));assert.ok(!foundation.includes('corl'));assert.ok(foundation.includes('acl'));assert.ok(!embodied.includes('acl'));
 for(const id of ['cvpr','icml','rlc']){assert.ok(embodied.includes(id));assert.ok(foundation.includes(id))}
 assert.equal(new Set(ids({})).size,series.length);assert.equal(series.length,24);
});
test('domain and subfield intersect; switching domains clears incompatible subfields',()=>{
 assert.deepEqual(ids({domain:'foundation',category:'robotics'}),[]);
 assert.ok(ids({domain:'foundation',category:'nlp'}).includes('colm'));
 assert.deepEqual(normalizeScope(taxonomy,'embodied','nlp'),{domain:'embodied',category:''});
 assert.deepEqual(normalizeScope(taxonomy,'foundation','vision'),{domain:'foundation',category:'vision'});
 assert.deepEqual(normalizeScope(taxonomy,'invalid','invalid'),{domain:'',category:''});
 assert.equal(normalizeScope(taxonomy,'','','机器人').category,'robotics');
 assert.ok(!availableCategories(taxonomy,series,'embodied').includes('nlp'));
});
test('cross-cutting keywords support Chinese, English and composed benchmark queries',()=>{
 assert.ok(ids({query:'仿真 benchmark'}).includes('siggraph'));assert.ok(ids({query:'仿真benchmark'}).includes('rlc'));
 assert.ok(ids({domain:'foundation',query:'ＮＬＰ agent'}).includes('acl'));
 assert.ok(ids({query:'video generation'}).includes('cvpr'));assert.ok(ids({query:'视频生成模型'}).includes('siggraph'));
 assert.ok(ids({query:'RAG'}).includes('sigir'));assert.deepEqual(ids({query:'zzzznonexistent'}),[]);
});
test('filtered hero follows research scope; commitment and RLJ eligibility are never first cutoffs',()=>{
 const now=Date.parse('2026-12-05T08:00:00Z');
 assert.equal(nearestDeadline(filterSeries(series,taxonomy,{domain:'foundation',category:'nlp'}),now).id,'acl');
 for(const id of ['naacl','rlc'])assert.equal(nearestDeadline(series.filter(s=>s.id===id),now),null);
 assert.equal(nearestDeadline(filterSeries(series,taxonomy,{domain:'embodied',category:'simulation'}),now).id,'siggraph');
});
