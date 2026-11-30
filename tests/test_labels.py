import unittest

from pilot.labels import label_key


class TestLabelKey(unittest.TestCase):
    def test_normalizes_label_to_key(self):
        self.assertEqual(label_key("  Hello World  "), "hello-world")
