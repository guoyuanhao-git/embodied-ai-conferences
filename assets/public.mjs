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

// Display precision follows evidence: a calendar day never becomes a countdown.
export function countdownParts(edition,now=Date.now()) {
 const deadline=entry(edition);
 if(edition.verification!=='verified'||edition.announcement!=='cfp'||!deadline?.precise||!Number.isFinite(deadline.end)||deadline.end<=now)return null;
 const minutes=Math.ceil((deadline.end-now)/60000);
 return {days:Math.floor(minutes/1440),hours:Math.floor(minutes%1440/60),minutes:minutes%60};
}
export function reviewStatus(e) {
 if(e.verification==='failed')return 'failed';
 if(e.verification==='conflict')return 'conflict';
 if(e.announcement==='unverified')return 'registry';
 if(e.announcement==='meeting')return 'meeting';
 if(!entry(e))return 'entry';
 if(e.verification!=='verified')return 'unverified';
 return entry(e).precise?'verified':'time';
}
