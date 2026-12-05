import {phase,entry} from './logic.mjs';
// Public site: no account preference or legacy browser focus can affect this result.
export function nearestDeadline(series,now=Date.now()) {
 const candidates=series.flatMap(s=>s.editions.filter(e=>
  e.verification==='verified' && e.announcement==='cfp' &&
  !(e.entryKey==='paper' && e.paperAudience!=='all') &&
  ['upcoming','uncertain'].includes(phase(e,now))
 ).map(e=>({...s,...e})));
 return candidates.sort((a,b)=>entry(a).sort-entry(b).sort || a.name.localeCompare(b.name))[0]||null;
}
