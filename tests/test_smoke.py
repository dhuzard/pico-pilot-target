import unittest
from pilot.counts import clamp_count


class TestSmoke(unittest.TestCase):
    def test_positive_count(self):
        self.assertEqual(clamp_count(5), 5)
