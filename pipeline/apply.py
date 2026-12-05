"""Apply a reviewed, literal-evidence candidate against an exact revision."""
import argparse,copy,json,os
from pathlib import Path
from datetime import datetime,timezone
from .catalog import validate
from .evidence import validated_editions
from .sources import allowed

def merge(old,candidate,registry):
    if candidate.get('baseRevision')!=old['revision']:raise ValueError('Stale revision')
    result=copy.deepcopy(old); now=datetime.now(timezone.utc);checks=[]
    ids=set()
    for item in candidate['series']:
        if item['id'] in ids:raise ValueError('Duplicate series')
        ids.add(item['id'])
        source=next(r for r in registry if r['id']==item['id']); live=next(r for r in result['series'] if r['id']==item['id'])
        pages=item['pages']
        if len({p['id'] for p in pages})!=len(pages):raise ValueError('Duplicate source ids')
        if not all(allowed(p['url'],source['domains']) for p in pages):raise ValueError('Unofficial source')
        for edition in validated_editions({'editions':item['editions']},pages,live,now.date().isoformat()):
            existing=next((e for e in live['editions'] if e['year']==edition['year']),None)
            if existing:live['editions'][live['editions'].index(existing)]={**existing,**edition}
            else:live['editions'].append(edition)
            checks.append({'id':item['id'],'year':edition['year'],'outcome':edition['verification'],'summary':edition['evidence']})
    result.update(revision=old['revision']+1,updatedAt=now.isoformat(),lastRunAt=now.isoformat())
    result['updates']=[{'at':now.isoformat(),'kind':'reviewed-check','summary':'Reviewed official evidence applied','checks':checks},*old['updates']][:60]
    result['provenance']={**old.get('provenance',{}),'kind':'mixed','description':'Verified editions and explicitly unverified registry entries; historical import incomplete'}
    return validate(result,old)

def main():
    p=argparse.ArgumentParser();p.add_argument('candidate');p.add_argument('--catalog',default='data/catalog.json');p.add_argument('--output',default='work/catalog.candidate.json');a=p.parse_args()
    old=json.loads(Path(a.catalog).read_text());candidate=json.loads(Path(a.candidate).read_text());registry=json.loads(Path('data/registry.json').read_text())
    value=merge(old,candidate,registry);target=Path(a.output);target.parent.mkdir(parents=True,exist_ok=True)
    temp=target.with_suffix('.tmp');temp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n');os.replace(temp,target)
    print('Validated candidate written; review its diff before replacing data/catalog.json')
if __name__=='__main__':main()
