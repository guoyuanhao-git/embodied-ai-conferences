import json,tempfile,unittest
from pathlib import Path
from datetime import datetime,timedelta,timezone
from pipeline.scheduler import slots,next_slot,prepare,execute

NOW=datetime(2026,12,6,7,tzinfo=timezone.utc)
class SchedulerTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
 def result(self,mode):return {'coverage':{'allAttempted':True,'budgetDeferred':0,'failed':17},'candidates':[]}
 def test_slots_and_month_year_boundaries(self):
  s=slots(NOW);self.assertEqual(s['daily'].hour,2);self.assertEqual(s['weekly'].day,6);self.assertEqual(s['near'].day,5)
  self.assertEqual(next_slot('monthly',s['monthly']).isoformat(),'2027-01-01T04:47:00+00:00')
  before=slots(NOW.replace(hour=2,minute=0));self.assertEqual(before['daily'].day,5);self.assertEqual(before['weekly'].day,29)
 def test_catchup_priority_and_completed_task_not_repeated(self):
  self.assertEqual(prepare(self.root,NOW)['mode'],'daily');self.assertTrue(execute(self.root,self.result,NOW))
  self.assertEqual(prepare(self.root,NOW)['mode'],'weekly');self.assertTrue(execute(self.root,self.result,NOW))
  self.assertEqual(prepare(self.root,NOW)['mode'],'monthly');self.assertTrue(execute(self.root,self.result,NOW))
  self.assertIsNone(prepare(self.root,NOW)['mode'])
  state=json.loads((self.root/'data/scheduler-status.json').read_text());self.assertEqual(state['tasks']['near']['status'],'covered')
 def test_crash_claim_survives_and_retry_is_bounded(self):
  prepare(self.root,NOW)
  self.assertNotEqual(prepare(self.root,NOW+timedelta(minutes=30))['mode'],'daily')
  self.assertEqual(prepare(self.root,NOW+timedelta(hours=1))['mode'],'daily')
  self.assertNotEqual(prepare(self.root,NOW+timedelta(hours=2))['mode'],'daily')
  state=json.loads((self.root/'data/scheduler-status.json').read_text());self.assertEqual(state['tasks']['daily']['status'],'exhausted')
 def test_failure_does_not_mark_complete_or_expose_exception(self):
  prepare(self.root,NOW)
  def fail(mode):raise RuntimeError('sensitive provider response')
  self.assertFalse(execute(self.root,fail,NOW));text=(self.root/'data/scheduler-status.json').read_text()
  self.assertNotIn('sensitive',text);self.assertEqual(json.loads(text)['tasks']['daily']['status'],'retry')
 def test_budget_exhaustion_is_retry_not_completion(self):
  prepare(self.root,NOW)
  self.assertFalse(execute(self.root,lambda m:{'coverage':{'allAttempted':True,'budgetDeferred':1}},NOW))
 def test_new_daily_slot_runs_after_previous_completion(self):
  prepare(self.root,NOW);execute(self.root,self.result,NOW)
  self.assertEqual(prepare(self.root,NOW+timedelta(days=1))['mode'],'daily')
if __name__=='__main__':unittest.main()
