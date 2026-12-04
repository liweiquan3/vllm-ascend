import unittest

from bot_review_test.sample import normalize_repo_name


class NormalizeRepoNameTest(unittest.TestCase):
    def test_lowercases_and_strips_suffix(self):
        self.assertEqual(normalize_repo_name("Org/Repo.git"), "org/repo")

    def test_rejects_missing_owner(self):
        with self.assertRaises(ValueError):
            normalize_repo_name("repo")


if __name__ == "__main__":
    unittest.main()
