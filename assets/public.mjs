import {phase,entry,bounds,chooseEdition} from './logic.mjs';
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

// Public schedule follows both the first submission and eligible full-paper stages.
// It remains separate from first-entry opportunity helpers used by API consumers.
export function submissionStage(e,now=Date.now()) {
 if(e.submissionProcess==='rolling-journal'||e.announcement!=='cfp')return null;
 const first=entry(e),open=d=>d&&Number.isFinite(d.end)&&(d.precise?now<d.end:now<=d.end);
 if(!first)return null;
 if(open(first)){
  if(e.entryKey==='paper'&&e.paperAudience!=='all')return null;
  return {...first,key:e.entryKey,audience:'first'};
 }
 const paper=bounds(e,'paper');
 if(e.entryKey==='abstract'&&['registered','invited'].includes(e.paperAudience)&&open(paper))return {...paper,key:'paper',audience:e.paperAudience};
 return null;
}
export function schedulePhase(e,now=Date.now()) {
 const node=submissionStage(e,now);
 if(node)return node.audience!=='first'?'followup':!node.precise&&now>=node.start?'uncertain':'upcoming';
 if(e.submissionProcess==='rolling-journal'||e.announcement!=='cfp')return 'pending';
 const first=entry(e),paper=bounds(e,'paper');
 if(e.entryKey==='abstract'&&!paper)return 'pending';
 const elapsed=d=>d&&(d.precise?now>=d.end:now>d.end);
 return (paper?elapsed(paper)&&(!first||elapsed(first)):elapsed(first))?'closed':'pending';
}
export function scheduleClosed(e,now=Date.now()){return schedulePhase(e,now)==='closed'}
export function compareSchedule(a,b,now=Date.now()) {
 const na=submissionStage(a,now),nb=submissionStage(b,now),order=e=>scheduleClosed(e,now)?2:submissionStage(e,now)?0:1;
 const d=order(a)-order(b);if(d)return d;
 if(na&&nb)return na.sort-nb.sort||a.name.localeCompare(b.name)||a.year-b.year;
 if(scheduleClosed(a,now))return (bounds(b,'paper')?.sort||entry(b)?.sort||0)-(bounds(a,'paper')?.sort||entry(a)?.sort||0)||a.name.localeCompare(b.name);
 return a.name.localeCompare(b.name);
}
export function selectedSchedule(s,now=Date.now()) {
 const viable=s.editions.filter(e=>submissionStage(e,now)).map(e=>({...s,...e})).sort((a,b)=>compareSchedule(a,b,now));
 return viable[0]||{...s,...chooseEdition(s,now)};
}
export function upcomingConferences(series,now=Date.now()) {
 const rows=series.flatMap(s=>s.editions.filter(e=>e.verification==='verified'&&submissionStage(e,now)).map(e=>({...s,...e}))).sort((a,b)=>compareSchedule(a,b,now));
 const seen=new Set();return rows.filter(s=>{if(seen.has(s.id))return false;seen.add(s.id);return true}).slice(0,2);
}
export function stageCountdown(e,now=Date.now()) {
 const d=submissionStage(e,now);if(e.verification!=='verified'||!d?.precise||d.end<=now)return null;
 const m=Math.ceil((d.end-now)/60000);return {days:Math.floor(m/1440),hours:Math.floor(m%1440/60),minutes:m%60};
}
