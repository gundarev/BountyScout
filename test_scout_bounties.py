import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import scout_bounties


class TestFormatOpportunityWord(unittest.TestCase):
    def test_singular(self):
        self.assertEqual(scout_bounties.format_opportunity_word(1), "opportunity")

    def test_plural(self):
        self.assertEqual(scout_bounties.format_opportunity_word(2), "opportunities")
        self.assertEqual(scout_bounties.format_opportunity_word(18), "opportunities")

    def test_singular_capitalized(self):
        self.assertEqual(
            scout_bounties.format_opportunity_word(1, capitalized=True), "Opportunity"
        )

    def test_plural_capitalized(self):
        self.assertEqual(
            scout_bounties.format_opportunity_word(18, capitalized=True), "Opportunities"
        )

    def test_never_produces_broken_spelling(self):
        for count in range(0, 30):
            word = scout_bounties.format_opportunity_word(count)
            self.assertNotIn("opportunityie", word)
            self.assertNotIn("opportunityy", word)


class TestIsCleanCandidate(unittest.TestCase):
    def test_clean_issue(self):
        item = {"title": "Add feature", "body": "Please implement", "comments": 3}
        self.assertTrue(scout_bounties.is_clean_candidate(item))

    def test_skips_pull_request(self):
        item = {"title": "Fix", "body": "", "pull_request": {}}
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_skips_assigned(self):
        item = {"title": "Fix", "body": "", "assignees": [{"login": "x"}]}
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_skips_overcrowded(self):
        item = {"title": "Fix", "body": "", "comments": 30}
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_skips_spam(self):
        item = {"title": "Crypto airdrop", "body": "", "comments": 0}
        self.assertFalse(scout_bounties.is_clean_candidate(item))


if __name__ == "__main__":
    unittest.main()