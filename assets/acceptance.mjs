import {rate,escapeHTML as esc} from './ui.mjs';

/** Fixed 0–100% scale; gaps break segments, including a missing middle edition. */
export function trendHTML({id,records,href,lang='zh'}) {
  const t=(zh,en)=>lang==='zh'?zh:en;
  const rows=[...records].sort((a,b)=>a.year-b.year).slice(-5);
  const labels=rows.map(row=>`${row.year}: ${rate(row)===null?t('待核实','unverified'):(row.approximate?'≈ ':'')+rate(row)+'%'}`);
  let previous=null,lines='',marks='';
  rows.forEach((row,index)=>{
    const x=rows.length===1?150:26+index*248/Math.max(rows.length-1,1),v=rate(row);
    const y=v===null?61:77-v*.58;
    if(v===null){previous=null;marks+=`<text class="trend-gap" x="${x}" y="${y}">—</text>`;}
    else {
      if(previous)lines+=`<line x1="${previous.x}" y1="${previous.y}" x2="${x}" y2="${y}"/>`;
      const qualified=['reported','preliminary','conflicting','snapshot'].includes(row.status);
      const status={reported:t('转述，待交叉核查','reported; cross-check pending'),preliminary:t('初步结果','preliminary'),conflicting:t('来源有差异','conflicting sources'),snapshot:t('历史快照','historical snapshot')}[row.status]||t('已核查','checked');
      marks+=`<g data-chart-year="${row.year}"><title>${esc(labels[index]+' · '+status+' · '+(row.track?.[lang]||''))}</title><circle class="${qualified?'qualified':''}" cx="${x}" cy="${y}" r="3.2"/><text x="${x}" y="${y-9}">${row.approximate?'≈':''}${v}%</text></g>`;
      previous={x,y};
    }
    marks+=`<text class="trend-year" x="${x}" y="101">${row.year}</text>`;
  });
  const target=/^conference\.html\?/.test(href)?esc(href):'#';
  return `<div class="acceptance-trend"><div class="trend-heading"><span>${rows.length<5?t('历届录用率','Acceptance history'):t('近五届录用率','Last five editions')}</span><a href="${target}">${t('统计 ↗','Statistics ↗')}</a></div><svg viewBox="0 0 300 110" role="img" aria-label="${esc(id+' · '+labels.join('; '))}"><title>${esc(t('录用率，纵轴 0–100%；空缺不连线','Acceptance rates, 0–100% scale; gaps are not connected'))}</title><path class="trend-baseline" d="M16 80H284"/><g class="trend-lines">${lines}</g>${marks}</svg></div>`;
}
