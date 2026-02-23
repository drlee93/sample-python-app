"""Tests for statistics_utils module."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from statistics_utils import mean, median, mode, std_dev, normalize, percentile, summary


class TestStatisticsUtils(unittest.TestCase):

    def test_mean(self):
        self.assertEqual(mean([1, 2, 3, 4, 5]), 3.0)
        self.assertEqual(mean([10, 20]), 15.0)

    def test_median_odd(self):
        self.assertEqual(median([3, 1, 2]), 2)

    def test_median_even(self):
        self.assertEqual(median([1, 2, 3, 4]), 2.5)

    def test_mode(self):
        self.assertIn(2, mode([1, 2, 2, 3]))

    def test_std_dev(self):
        result = std_dev([2, 4, 4, 4, 5, 5, 7, 9])
        self.assertAlmostEqual(result, 2.0, places=1)

    def test_normalize(self):
        result = normalize([0, 5, 10])
        self.assertEqual(result, [0.0, 0.5, 1.0])

    def test_percentile(self):
        data = list(range(1, 101))
        self.assertAlmostEqual(percentile(data, 50), 50.5, places=0)

    def test_summary_keys(self):
        result = summary([1, 2, 3, 4, 5])
        for key in ["count", "mean", "median", "mode", "std_dev", "min", "max"]:
            self.assertIn(key, result)

    # Missing: test for empty list edge cases


if __name__ == "__main__":
    unittest.main()
