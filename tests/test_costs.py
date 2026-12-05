import unittest
from pipeline.costs import estimate
class CostTests(unittest.TestCase):
 def test_cached_and_uncached_tokens_have_different_rates(self):
  cost=estimate({'requestedModel':'deepseek-flash','inputTokens':1000000,'outputTokens':1000000,'cacheHitTokens':500000,'cacheBreakdownComplete':True,'reportedUsageCalls':1,'calls':1})
  self.assertEqual(cost['minimum'],4.51);self.assertEqual(cost['maximum'],9.02);self.assertTrue(cost['usageComplete'])
 def test_missing_usage_and_unknown_provider_not_reported_as_exact_cost(self):
  cost=estimate({'requestedModel':'deepseek-flash','inputTokens':1000000,'outputTokens':0,'reportedUsageCalls':1,'calls':2})
  self.assertEqual(cost['minimum'],0.02);self.assertEqual(cost['maximum'],2);self.assertFalse(cost['usageComplete'])
  self.assertFalse(estimate({'requestedModel':'deepseek-flash'},official=False)['available'])
  self.assertFalse(estimate({'requestedModel':'unknown'})['available'])
if __name__=='__main__':unittest.main()
