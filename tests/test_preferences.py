import copy,json,unittest
from pathlib import Path
from pipeline.preferences import summarize_titles,validate_preferences

class PreferenceTests(unittest.TestCase):
    def setUp(self):
        self.catalog=json.loads(Path('data/catalog.json').read_text())
        self.data=json.loads(Path('data/preferences.json').read_text())
        self.coverage=json.loads(Path('data/acceptance-coverage.json').read_text())
    def test_published_data(self):
        validate_preferences(self.catalog,self.data,self.coverage)
    def test_no_invented_themes_without_sources(self):
        row=self.data['series']['cvpr'][0];row['status']='pending';row['topics']=['video']
        with self.assertRaises(ValueError):validate_preferences(self.catalog,self.data,self.coverage)
    def test_actual_biennial_editions_required(self):
        self.data['series']['iccv'][0]['year']=2026
        with self.assertRaises(ValueError):validate_preferences(self.catalog,self.data,self.coverage)
    def test_duplicate_titles_do_not_create_artificial_topics(self):
        topics,counts=summarize_titles(['A video benchmark']*30)
        self.assertEqual(topics,[]);self.assertEqual(counts['video'],1)
    def test_topics_can_overlap_without_becoming_acceptance_rates(self):
        topics,counts=summarize_titles([f'Video generation benchmark {i}' for i in range(25)])
        self.assertIn('video',topics);self.assertIn('generation',topics);self.assertEqual(counts['evaluation'],25)
