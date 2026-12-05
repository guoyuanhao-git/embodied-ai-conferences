import copy,json,unittest
from pathlib import Path
from pipeline.catalog import validate
from pipeline.apply import merge
from pipeline.sources import allowed
from pipeline.research import parse
from pipeline.taxonomy import validate_taxonomy
from pipeline.evidence import time_in_quote,validated_editions
from datetime import datetime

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

 def test_actual_taxonomy(self):
  tax=json.loads(Path('data/taxonomy.json').read_text());validate_taxonomy(self.catalog,tax)
  broken=copy.deepcopy(self.catalog);broken['series'][0]['researchDomains']=['unknown']
  with self.assertRaises(ValueError):validate_taxonomy(broken,tax)
 def test_punctuated_clock_and_commitment_guard(self):
  self.assertTrue(time_in_quote(datetime.fromisoformat('2026-12-23T23:59:00-12:00'),'11:59 p.m. UTC -12h'))
  self.assertFalse(time_in_quote(datetime.fromisoformat('2026-12-23T11:59:00-12:00'),'11:59 p.m. UTC -12h'))
  changed=copy.deepcopy(self.catalog);naacl=next(s for s in changed['series'] if s['id']=='naacl')['editions'][0];naacl['submissionProcess']='direct'
  with self.assertRaises(ValueError):validate(changed)
 def test_commitment_requires_literal_date_evidence(self):
  s=next(s for s in self.catalog['series'] if s['id']=='naacl');row=copy.deepcopy(s['editions'][0]);row.pop('sourceProofs')
  row.update(paper='2026-10-12T23:59:00-12:00',commitment='2026-12-24T23:59:00-12:00',proofs=[{'field':f,'source':'1','quote':q} for f,q in [('edition','NAACL 2027'),('paper','October 12, 2026'),('commitment','December 23, 2026'),('rules','submit to ARR'),('timezone','23:59 AoE')]])
  pages=[{'id':'1','url':row['source'],'text':'NAACL 2027 October 12, 2026 December 23, 2026 submit to ARR 23:59 AoE'}]
  with self.assertRaises(ValueError):validated_editions({'editions':[row]},pages,s,'2026-12-05')
 def test_new_directory_classifications_have_independent_evidence(self):
  ratings=json.loads(Path('data/classifications.json').read_text())
  for ident in ['acl','emnlp','naacl','colm','aamas','rlc','mlsys','hri','siggraph','3dv','sigir']:
   for key in ['ccf','th']:
    value=ratings['entries'][ident][key];self.assertEqual(value['checked'],'2026-12-05');self.assertTrue(value['source'].endswith('.pdf'));self.assertTrue(value['method'])
