import unittest

from review_status import BOT, evidence


class ReviewStatusTests(unittest.TestCase):
    def setUp(self):
        self.pr = {
            "url": "pr",
            "state": "OPEN",
            "isDraft": False,
            "headRefOid": "a" * 40,
        }
        for key in ("comments", "reviews"):
            self.pr[key] = {"pageInfo": {"hasPreviousPage": False}, "nodes": []}
        self.comment = {
            "author": BOT,
            "url": "comment",
            "body": '<!-- codex-review-state:v1 {"code_review":{"commit_sha":"'
            + "a" * 40
            + '","status":"completed","has_any_findings":false}} -->',
        }
        self.pr["comments"]["nodes"].append(self.comment)

    def test_comment_only(self):
        self.assertIn("comment completed findings=False", list(evidence(self.pr))[1])

    def test_receipt_is_only_a_hint(self):
        self.comment["body"] = (
            "<!-- codex-review-receipt:v1 -->\n**Reviewed commit:** `aaaaaaaaaa`"
        )
        self.assertIn(
            "Receipt for aaaaaaaaaa (verify full SHA)", list(evidence(self.pr))[1]
        )

    def test_changed_head(self):
        self.pr["headRefOid"] = "b" * 40
        self.assertTrue(list(evidence(self.pr))[1].startswith("Other commit"))

    def test_user_text_is_not_evidence(self):
        self.comment["author"] = dict(BOT, __typename="User")
        self.assertEqual(len(list(evidence(self.pr))), 1)
        self.comment["body"] = "@codex review"
        self.assertIn("commit unverified", list(evidence(self.pr))[1])

    def test_unknown_and_security_only_results(self):
        for body in ("unrecognized", "{", '{"security_review":{"status":"completed"}}'):
            self.comment["body"] = f"<!-- codex-review-state:v1 {body} -->"
            self.assertIn(
                "Unverified commit comment unknown", list(evidence(self.pr))[1]
            )

    def test_running_is_not_a_result(self):
        self.comment["body"] = self.comment["body"].replace("completed", "running")
        self.assertIn("running findings=unknown", list(evidence(self.pr))[1])

    def test_formal_review_and_incomplete_history(self):
        self.pr["reviews"]["pageInfo"]["hasPreviousPage"] = True
        self.pr["reviews"]["nodes"].append(
            {
                "author": BOT,
                "state": "COMMENTED",
                "url": "review",
                "commit": {"oid": "a" * 40},
            }
        )
        lines = list(evidence(self.pr))
        self.assertIn("Incomplete reviews", lines[2])
        self.assertIn("formal review COMMENTED", lines[3])
