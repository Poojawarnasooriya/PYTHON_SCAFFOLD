import unittest

from model_utils import classify_score


class TestClassifyScore(unittest.TestCase):
    def test_high_score(self):
        self.assertEqual(classify_score(70), "high")
        self.assertEqual(classify_score(85), "high")

    def test_medium_score(self):
        self.assertEqual(classify_score(40), "medium")
        self.assertEqual(classify_score(69), "medium")

    def test_low_score(self):
        self.assertEqual(classify_score(0), "low")
        self.assertEqual(classify_score(39), "low")


if __name__ == "__main__":
    unittest.main()
