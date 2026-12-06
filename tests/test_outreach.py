"""Exercise release gating, duplicates and review-only output."""

import json
import tempfile
import unittest
from pathlib import Path

from research.outreach import prepare, write_packet


def release(identifier=2, **updates):
    result = {"result_id": "reference-witness-v1", "kind": "negative-result",
              "finding": "A shared-reference case triggered an alert.",
              "scope": "Synthetic only.", "evidence_asset": "replay.zip"}
    row = {"id": identifier, "tag_name": f"evidence-{identifier}", "draft": False,
           "prerelease": False, "published_at": f"2026-12-0{identifier}T18:00:00Z",
           "assets": [{"state": "uploaded", "name": "replay.zip"}],
           "body": f"```rdim-result\n{json.dumps(result)}\n```"}
    return row | updates


class OutreachTests(unittest.TestCase):
    def test_meaningful_release(self):
        packet, _ = prepare(release(), [], "gando-code/rdim")
        self.assertEqual(len(packet["drafts"]), 3)
        self.assertIn("Synthetic only.", packet["drafts"][0]["body"])
        with tempfile.TemporaryDirectory() as scratch:
            write_packet(Path(scratch), packet)
            contents = (Path(scratch) / "pitches.md").read_text()
            self.assertEqual(contents.count("https://mail.google.com/mail/?view=cm"), 3)

    def test_skips_ordinary_or_prerelease(self):
        for item in (release(body="Maintenance"), release(prerelease=True)):
            self.assertIsNone(prepare(item, [], "gando-code/rdim")[0])

    def test_skips_duplicate_but_supports_rerun(self):
        self.assertIsNone(prepare(release(), [release(1)], "gando-code/rdim")[0])
        self.assertIsNotNone(prepare(release(), [release()], "gando-code/rdim")[0])

    def test_requires_real_evidence_asset(self):
        with self.assertRaisesRegex(ValueError, "evidence file"):
            prepare(release(assets=[]), [], "gando-code/rdim")
