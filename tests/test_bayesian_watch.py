import unittest
from bayesian_watch.core import WelfordStats, beta_binomial_update, detect_cusum_shifts, ewma_series

class TestBayesianWatch(unittest.TestCase):
    def test_welford_and_cusum_detects_shift(self):
        w = WelfordStats()
        for x in [10, 12, 14]:
            w.update(x)
        self.assertAlmostEqual(w.mean, 12.0)
        vals = [10.0, 10.2, 9.8, 10.1, 9.9, 10.0, 10.1, 9.9, 14.0, 14.5, 15.0, 14.8]
        res = detect_cusum_shifts(vals, warmup=8)
        self.assertGreaterEqual(len(res["alarms"]), 1)
        self.assertEqual(res["alarms"][0]["direction"], "UP")

    def test_ewma_and_beta_binomial(self):
        ew = ewma_series([10.0, 20.0, 20.0], alpha=0.5)
        self.assertAlmostEqual(ew[1], 15.0)
        bb = beta_binomial_update(1.0, 1.0, 8, 10)
        self.assertAlmostEqual(bb["posterior_mean"], 9 / 12, places=4)
