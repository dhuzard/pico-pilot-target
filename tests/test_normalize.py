import unittest

from pilot.normalize import normalize_label


class NormalizeLabelTests(unittest.TestCase):
    def test_trims_and_lowercases(self):
        self.assertEqual(normalize_label("  Hello  "), "hello")

    def test_empty_string(self):
        self.assertEqual(normalize_label(""), "")

    def test_normalizes_whitespace_and_mixed_case(self):
        self.assertEqual(normalize_label("\tMiXeD Label\n"), "mixed label")


if __name__ == "__main__":
    unittest.main()
