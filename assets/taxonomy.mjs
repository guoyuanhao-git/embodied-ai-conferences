const legacy={机器人:'robotics','视觉与多模态':'vision','学习与决策':'learning'};
export function normalizeScope(taxonomy,domain='',category='',group='') {
 domain=Object.hasOwn(taxonomy.domains,domain)?domain:'';
 category=category||legacy[group]||'';
 if(!Object.hasOwn(taxonomy.categories,category)||(domain&&!taxonomy.domains[domain].categories.includes(category)))category='';
 return {domain,category};
}
export function availableCategories(taxonomy,series,domain='') {
 const allowed=domain?taxonomy.domains[domain]?.categories||[]:Object.keys(taxonomy.categories);
 return allowed.filter(c=>series.some(s=>(!domain||s.researchDomains?.includes(domain))&&s.categories?.includes(c)));
}
export function filterSeries(series,taxonomy,{domain='',category='',query=''}={}) {
 const words=query.normalize('NFKC').toLowerCase().trim().split(/\s+/).filter(Boolean);
 return series.filter(s=>{
  if(domain&&!s.researchDomains?.includes(domain)||category&&!s.categories?.includes(category))return false;
  const labels=[...(s.researchDomains||[]).flatMap(k=>Object.values(taxonomy.domains[k]?.label||{})),...(s.categories||[]).flatMap(k=>Object.values(taxonomy.categories[k]?.label||{})),...(s.topicTags||[]).flatMap(k=>{const t=taxonomy.topics[k];return t?[...Object.values(t.label),...(t.aliases||[])]:[]})];
  const text=[s.name,s.id,s.topics,s.group,...labels].join(' ').normalize('NFKC').toLowerCase();
  return words.every(w=>text.includes(w));
 });
}
