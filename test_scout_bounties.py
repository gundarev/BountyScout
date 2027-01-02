import unittest

import scout_bounties


class TestIsCleanCandidate(unittest.TestCase):
    def _item(self, title, body="", comments=0, assignees=None, pull_request=False):
        item = {
            "title": title,
            "body": body,
            "comments": comments,
            "assignees": assignees or [],
            "html_url": "https://github.com/owner/repo/issues/1",
        }
        if pull_request:
            item["pull_request"] = {}
        return item

    def test_accepts_genuine_bounty(self):
        item = self._item("Fix memory leak in parser", "We pay $100 for a PR fixing this.")
        self.assertTrue(scout_bounties.is_clean_candidate(item))

    def test_rejects_pull_request(self):
        item = self._item("Fix bug", pull_request=True)
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_assigned(self):
        item = self._item("Fix bug", assignees=[{"login": "someone"}])
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_overcrowded(self):
        item = self._item("Fix bug", comments=scout_bounties.MAX_COMMENTS + 1)
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_crypto_spam(self):
        item = self._item("Earn USDC by completing tasks", "airdrop referral")
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_bounty_proposal_docs(self):
        item = self._item(
            "[Bounty Proposal][Docs] Simplified Chinese (zh-CN) plugin author guide",
            "50 USDC, awaiting maintainer confirmation",
        )
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_translation_proposal(self):
        item = self._item(
            "[Bounty Proposal][Content] Indonesian (id) GitHub Guide + Code of Conduct",
            "50 USDC",
        )
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_auto_tracked_targets(self):
        item = self._item("🎯 Bounty targets (auto-tracked)", "auto-tracked list")
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_oversight_order(self):
        item = self._item(
            "[OVERSIGHT] ORDER-0078: Track A + Track B + Browser Signer Hard-Block",
            "",
        )
        self.assertFalse(scout_bounties.is_clean_candidate(item))

    def test_rejects_bounty_alert_issue(self):
        item = self._item("🎯 Bounty Alert: 16 New Opportunities found", "")
        self.assertFalse(scout_bounties.is_clean_candidate(item))


if __name__ == "__main__":
    unittest.main()