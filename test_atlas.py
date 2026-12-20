import unittest
from atlas import Project, assess, rank_portfolio

class RiskTests(unittest.TestCase):
    def test_reference(self):
        r = assess(Project("A", 5, 2, 85, 90))
        self.assertEqual(r["score"], 41.5)
        self.assertEqual(r["level"], "high")
    def test_healthy(self):
        self.assertEqual(assess(Project("A", 0, 0, 100, 80))["score"], 0)
    def test_cap(self):
        self.assertEqual(assess(Project("A", 100, 20, 0, 100))["score"], 100)
    def test_thresholds(self):
        for score, level in [(20,"moderate"),(40,"high"),(65,"critical")]:
            self.assertEqual(assess(Project("A", score/2, 0, 100, 80))["level"], level)
    def test_invalid(self):
        for args in [(-1,0,100,80),(0,-1,100,80),(0,0,101,80),(0,0,100,float("nan"))]:
            with self.assertRaises(ValueError):
                Project("A", *args)
    def test_ranking(self):
        self.assertEqual(rank_portfolio([Project("A",0,0,100,80),Project("B",5,2,85,90)])[0]["project"],"B")
        self.assertEqual(rank_portfolio([]), [])
