import test from 'node:test';
import assert from 'node:assert/strict';
import {trendHTML} from '../assets/acceptance.mjs';
const chart=records=>trendHTML({id:'test',records,href:'conference.html?lang=en&id=test#acceptance',lang:'en'});
test('a single known rate is plotted rather than discarded',()=>{
  const html=chart([{year:2024,rate:20},{year:2025}]);
  assert.equal((html.match(/<circle /g)||[]).length,1);
  assert.match(html,/2024: 20%/);assert.match(html,/2025: unverified/);
  assert.equal((html.match(/<line /g)||[]).length,0);
});
test('unknown middle editions break the line and actual editions are retained',()=>{
  const html=chart([{year:2025,rate:40},{year:2021,rate:30},{year:2023},{year:2019,rate:25}]);
  assert.equal((html.match(/<line /g)||[]).length,1);
  assert.doesNotMatch(html,/>2022</);assert.match(html,/2023: unverified/);
});
test('count-based rates and preliminary qualifications remain accessible',()=>{
  const html=chart([{year:2026,accepted:25,submitted:100,rate:30,status:'preliminary'}]);
  assert.match(html,/25%/);assert.doesNotMatch(html,/30%/);assert.match(html,/preliminary/);assert.match(html,/class="qualified"/);
});
test('empty records and untrusted URLs produce no executable markup',()=>{
  assert.doesNotMatch(trendHTML({id:'<script>',records:[],href:'javascript:alert(1)'}),/<script>|javascript:/);
});
