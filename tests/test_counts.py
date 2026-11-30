import unittest

from pilot.counts import clamp_count


class ClampCountTests(unittest.TestCase):
    def test_negative_count_clamps_to_zero(self):
        self.assertEqual(clamp_count(-5), 0)

    def test_zero_count_remains_zero(self):
        self.assertEqual(clamp_count(0), 0)

    def test_positive_count_is_unchanged(self):
        self.assertEqual(clamp_count(5), 5)


if __name__ == "__main__":
    unittest.main()
