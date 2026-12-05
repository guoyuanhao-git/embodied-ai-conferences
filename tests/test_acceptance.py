import copy,json,unittest
from pathlib import Path
from pipeline.acceptance import validate_acceptance,has_rate
ROOT=Path(__file__).resolve().parents[1]
class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.catalog=json.loads((ROOT/'data/catalog.json').read_text())
        self.data=json.loads((ROOT/'data/acceptance.json').read_text())
        self.coverage=json.loads((ROOT/'data/acceptance-coverage.json').read_text())
    def test_all_series_actual_editions_and_provenance(self):
        validate_acceptance(self.catalog,self.data,self.coverage)
        self.assertEqual(len(self.data),24)
        self.assertEqual(sum(map(len,self.data.values())),116)
        self.assertEqual([r['year'] for r in self.data['naacl']],[2019,2021,2022,2024,2025])
        self.assertEqual([r['year'] for r in self.data['3dv']],[2021,2022,2024,2025,2026])
        self.assertEqual(len(self.data['colm']),3)
        self.assertEqual(len(self.data['rlc']),3)
    def test_rejects_fabricated_calendar_year_and_missing_conference(self):
        self.data['naacl'][0]['year']=2023
        with self.assertRaises(ValueError):validate_acceptance(self.catalog,self.data,self.coverage)
        del self.data['acl']
        with self.assertRaises(ValueError):validate_acceptance(self.catalog,self.data,self.coverage)
    def test_preliminary_cannot_be_promoted_to_final(self):
        self.data['colm'][-1]['status']='verified'
        with self.assertRaises(ValueError):validate_acceptance(self.catalog,self.data,self.coverage)
    def test_missing_statistics_do_not_become_zero_percent(self):
        self.assertFalse(has_rate({'accepted':None,'submitted':100,'rate':None}))
        self.assertTrue(has_rate({'accepted':0,'submitted':100,'rate':None}))
        self.assertFalse(has_rate({'accepted':0,'submitted':0,'rate':None}))
    def test_rejects_invalid_counts_and_evidence(self):
        for changes in [{'accepted':-1},{'rate':101},{'source':'javascript:alert(1)'},{'accepted':999999}]:
            data=copy.deepcopy(self.data);data['acl'][0].update(changes)
            with self.assertRaises(ValueError):validate_acceptance(self.catalog,data,self.coverage)
