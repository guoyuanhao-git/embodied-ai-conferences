import {entry} from './logic.mjs';
import {selectedSchedule} from './public.mjs';
import {rate} from './ui.mjs';

export function firstSubmission(e,now=Date.now()){
 if(e.submissionProcess==='rolling-journal')return 'rolling';
 if(e.announcement!=='cfp'||e.verification!=='verified'||!['abstract','paper'].includes(e.entryKey))return 'unverified';
 if(e.entryKey==='paper'&&e.paperAudience!=='all')return e.paperAudience==='invited'?'invited':e.paperAudience==='registered'?'registered':'unverified';
 const d=entry(e);if(!d||!Number.isFinite(d.start)||!Number.isFinite(d.end))return 'unverified';
 if(!d.precise&&now>=d.start&&now<=d.end)return 'uncertain';
 if(now<(d.precise?d.end:d.start))return 'open';
 return 'closed';
}
export function firstEdition(s,now=Date.now()){
 return s.editions.filter(e=>firstSubmission(e,now)==='open').map(e=>({...s,...e})).sort((a,b)=>entry(a).sort-entry(b).sort||a.year-b.year)[0]||null;
}
export function decisionEdition(s,now=Date.now()){return firstEdition(s,now)||selectedSchedule(s,now)}
export function comparisonIds(value,series){const valid=new Set(series.map(s=>s.id));return [...new Set((value||'').split(','))].filter(id=>valid.has(id)).slice(0,3)}
export function latestAcceptance(records=[]){
 return [...records].filter(r=>['verified','snapshot','reported','preliminary','conflicting','partial'].includes(r.status)&&Number.isFinite(rate(r))&&rate(r)>=0&&rate(r)<=100).sort((a,b)=>b.year-a.year)[0]||null;
}
