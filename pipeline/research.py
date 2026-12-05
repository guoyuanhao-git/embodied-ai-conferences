"""Build a title index from official 2025 main-conference pages; no model calls."""
import json,re,hashlib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from datetime import datetime,timezone
from .sources import fetch

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.active=None;self.depth=0
    def handle_starttag(self,tag,attrs):
        if tag=='a':self.active=[dict(attrs).get('href',''),[]]
    def handle_data(self,text):
        if self.active:self.active[1].append(text)
    def handle_endtag(self,tag):
        if tag=='a' and self.active:
            self.links.append((self.active[0],' '.join(' '.join(self.active[1]).split())));self.active=None

TAG_RULES=[('VLA',r'vision.language.action|\bvla\b'),('机器人操作',r'manipulat|grasp|dexter|robot'),('导航',r'navigat|locomot'),('世界模型',r'world model'),('强化学习',r'reinforcement|reward'),('模仿学习',r'imitation|demonstration'),('三维感知',r'\b3d\b|point cloud|depth'),('仿真到现实',r'sim.to.real|sim2real|real.to.sim'),('跨本体迁移',r'cross.embodiment')]

def parse(html,conference,base):
    p=Links();p.feed(html);seen=set();rows=[]
    for href,title in p.links:
        url=urljoin(base,href)
        valid=('openreview.net/forum?' in url or 'openreview.net/pdf?' in url) if conference=='corl' else ('/content/CVPR2025/html/' in url and url.endswith('.html'))
        if not valid or len(title)<15 or url in seen:continue
        seen.add(url)
        rows.append({'id':conference+'-2025-'+hashlib.sha256(url.encode()).hexdigest()[:12],'conference':conference,'year':2025,'title':title,'authors':[],'abstract':None,'track':'main','tags':[tag for tag,pattern in TAG_RULES if re.search(pattern,title,re.I)],'source':url,'catalogSource':base,'verification':'official-index','basis':'题名来自官方主会目录；方向标签由关键词规则产生，作者和摘要待补。','tagMethod':'title-keyword-v1'})
    return rows

def load_index(target):
    data=json.loads(target.read_text())
    if data.get('shards'):
        data['papers']=[p for shard in data['shards'] for p in json.loads((target.parent/shard).read_text())]
    return data

def save_index(target,data):
    folder=target.parent/'papers';folder.mkdir(exist_ok=True)
    # Remove only our generated chunks, never source/history files.
    for old in folder.glob('index-*.json'):old.unlink()
    rows=data.pop('papers');shards=[]
    for offset in range(0,len(rows),80):
        name=f'papers/index-{offset//80:03d}.json';shards.append(name)
        (target.parent/name).write_text(json.dumps(rows[offset:offset+80],ensure_ascii=False,separators=(',',':'))+'\n')
    data.update(shards=shards,paperCount=len(rows),schemaVersion=2)
    target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def main():
    sources=[('corl','https://2025.corl.org/program/main-conference',['2025.corl.org']),('cvpr','https://openaccess.thecvf.com/CVPR2025?day=all',['openaccess.thecvf.com'])]
    target=Path('data/research.json');old=load_index(target);papers=old['papers'];coverage=[]
    for conference,url,domains in sources:
        try:
            page=fetch(url,domains,max_bytes=12*1024*1024);rows=parse(page['html'],conference,url)
            if len(rows)<20:raise ValueError('Too few entries; preserve previous index')
            papers=[p for p in papers if not(p['conference']==conference and p['year']==2025)]+rows
            coverage.append({'conference':conference,'year':2025,'status':'official-index-parsed','count':len(rows),'source':url,'complete':False,'note':'Parsed entries; completeness requires comparison with official totals'})
        except Exception as e:coverage.append({'conference':conference,'year':2025,'status':'failed','source':url,'complete':False,'note':str(e)[:200]})
    old.update(papers=papers,coverage=coverage,checked=datetime.now(timezone.utc).date().isoformat(),note='官方主会目录题名索引；完整性尚未逐项核对。方向标签为关键词检索标签，不代表研究趋势。')
    save_index(target,old);print(json.dumps(coverage,ensure_ascii=False))
if __name__=='__main__':main()
