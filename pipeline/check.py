"""Fetch evidence to a review artifact; never overwrite published dates."""
import argparse,json
from pathlib import Path
from datetime import datetime,timezone
from .sources import fetch

def main():
    p=argparse.ArgumentParser();p.add_argument('--series');p.add_argument('--output',default='work/check.json');a=p.parse_args()
    registry=json.loads(Path('data/registry.json').read_text()); rows=[r for r in registry if not a.series or r['id']==a.series]
    if not rows: p.error('Unknown conference')
    result={'checkedAt':datetime.now(timezone.utc).isoformat(),'checks':[],'pages':[],'publication':'review-required'}
    for row in rows:
        for url in row['sources'][:6]:
            try:
                page=fetch(url,row['domains']);page.pop('html');page.update(id=str(len(result['pages'])+1),seriesId=row['id']);result['pages'].append(page)
                result['checks'].append({'id':row['id'],'source':url,'outcome':'fetched','summary':'Source fetched; deadlines require evidence review'})
            except Exception as e:result['checks'].append({'id':row['id'],'source':url,'outcome':'failed','summary':str(e)[:300]})
    target=Path(a.output);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(f"Fetched {len(result['pages'])} pages; published catalog unchanged")
if __name__=='__main__':main()
