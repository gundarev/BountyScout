import unittest

import scout_bounties


class TestPluralizeOpportunities(unittest.TestCase):
    def test_singular(self):
        self.assertEqual(scout_bounties.pluralize_opportunities(1), "opportunity")

    def test_plural(self):
        self.assertEqual(scout_bounties.pluralize_opportunities(2), "opportunities")
        self.assertEqual(scout_bounties.pluralize_opportunities(11), "opportunities")

    def test_zero_is_plural(self):
        self.assertEqual(scout_bounties.pluralize_opportunities(0), "opportunities")

    def test_capitalized(self):
        self.assertEqual(
            scout_bounties.pluralize_opportunities(1, capitalize=True), "Opportunity"
        )
        self.assertEqual(
            scout_bounties.pluralize_opportunities(11, capitalize=True), "Opportunities"
        )


class TestBuildIssueTitle(unittest.TestCase):
    def test_singular_title(self):
        self.assertEqual(
            scout_bounties.build_issue_title(1),
            "🎯 Bounty Alert: 1 New Opportunity found",
        )

    def test_plural_title_has_no_typo(self):
        title = scout_bounties.build_issue_title(11)
        self.assertEqual(title, "🎯 Bounty Alert: 11 New Opportunities found")
        self.assertNotIn("Opportunityies", title)


class TestIsCleanCandidate(unittest.TestCase):
    def _item(self, **overrides):
        base = {
            "title": "Fix bug in parser",
            "body": "A straightforward fix, paid via PR bounty.",
            "comments": 3,
        }
        base.update(overrides)
        return base

    def test_clean_candidate_passes(self):
        self.assertTrue(scout_bounties.is_clean_candidate(self._item()))

    def test_pull_request_skipped(self):
        item = self._item()
        item["pull_request"] = {"url": "https://example.com"}
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_assigned_skipped(self):
        self.assertFalse(
            scout_bounties.is_clean_candidate(self._item(assignees=["someone"]))
        )

    def test_overcrowded_skipped(self):
        self.assertFalse(
            scout_bounties.is_clean_candidate(
                self._item(comments=scout_bounties.MAX_COMMENTS + 1)
            )
        )

    def test_blocklisted_keyword_skipped(self):
        self.assertFalse(
            scout_bounties.is_clean_candidate(self._item(body="Join our airdrop now"))
        )


if __name__ == "__main__":
    unittest.main()