import copy,json,unittest
from pathlib import Path
from pipeline.catalog import validate
from pipeline.apply import merge
from pipeline.sources import allowed
from pipeline.research import parse

class PipelineTests(unittest.TestCase):
 def setUp(self):
  self.catalog=json.loads(Path('data/catalog.json').read_text());self.registry=json.loads(Path('data/registry.json').read_text())
 def test_actual_catalog(self):validate(self.catalog)
 def test_stale_candidate(self):
  with self.assertRaises(ValueError):merge(self.catalog,{'baseRevision':-1,'series':[]},self.registry)
 def test_no_deleted_series(self):
  new=copy.deepcopy(self.catalog);new['revision']+=1;new['series'].pop()
  with self.assertRaises(ValueError):validate(new,self.catalog)
 def test_no_erased_dates(self):
  old=copy.deepcopy(self.catalog);old['series'][0]['editions'][0]['paperDay']='2026-11-16'
  new=copy.deepcopy(old);new['revision']+=1;new['series'][0]['editions'][0]['paperDay']=None
  with self.assertRaises(ValueError):validate(new,old)
 def test_official_domain_boundary(self):
  self.assertTrue(allowed('https://2025.corl.org/program',['corl.org']))
  for u in ['https://corl.org.evil.test/','https://user@corl.org/','http://corl.org/','https://corl.org:1234/']:
   self.assertFalse(allowed(u,['corl.org']))
 def test_paper_index_excludes_navigation_and_deduplicates(self):
  html='<a href="/about">About this conference</a><a href="https://openreview.net/forum?id=abc">Robot manipulation with demonstrations</a><a href="https://openreview.net/forum?id=abc">Robot manipulation with demonstrations</a>'
  rows=parse(html,'corl','https://2025.corl.org/program/main-conference');self.assertEqual(len(rows),1);self.assertIn('机器人操作',rows[0]['tags'])
 def test_reject_unofficial_evidence(self):
  candidate={'baseRevision':self.catalog['revision'],'series':[{'id':'cvpr','pages':[{'id':'1','url':'https://evil.test','text':'x'}],'editions':[]}]}
  with self.assertRaises(ValueError):merge(self.catalog,candidate,self.registry)
 def test_failed_merge_does_not_mutate_source(self):
  old=copy.deepcopy(self.catalog)
  with self.assertRaises(ValueError):merge(self.catalog,{'baseRevision':-1,'series':[]},self.registry)
  self.assertEqual(old,self.catalog)
