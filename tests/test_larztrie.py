"""larztrie test suite - pure stdlib unittest, zero dependencies."""
import unittest
from larztrie import Trie


class TestTrie(unittest.TestCase):
    def setUp(self):
        self.t = Trie(["cat", "car", "card", "care", "dog", "do"])

    def test_contains_vs_prefix(self):
        self.assertTrue(self.t.contains("car"))
        self.assertFalse(self.t.contains("ca"))     # prefix, not a word
        self.assertTrue(self.t.starts_with("ca"))
        self.assertFalse(self.t.starts_with("xy"))

    def test_words_with_prefix(self):
        self.assertEqual(self.t.words_with_prefix("car"), ["car", "card", "care"])
        self.assertEqual(self.t.words_with_prefix("do"), ["do", "dog"])
        self.assertEqual(self.t.words_with_prefix("z"), [])

    def test_all_words_and_len(self):
        self.assertEqual(self.t.all_words(),
                         ["car", "card", "care", "cat", "do", "dog"])
        self.assertEqual(len(self.t), 6)

    def test_duplicate_insert(self):
        self.t.insert("cat")
        self.assertEqual(len(self.t), 6)

    def test_membership_and_remove(self):
        self.assertIn("dog", self.t)
        self.assertTrue(self.t.remove("dog"))
        self.assertNotIn("dog", self.t)
        self.assertTrue(self.t.starts_with("do"))   # 'do' still there
        self.assertFalse(self.t.remove("nope"))
        self.assertEqual(len(self.t), 5)


if __name__ == "__main__":
    unittest.main()
