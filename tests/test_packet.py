"""The packet audit: it must fail on a leak and pass on a suspicious-looking name."""

from __future__ import annotations

import unittest

from aam import packet


class PacketTest(unittest.TestCase):
    def test_build_keeps_only_allowed_keys(self):
        rows = [{"id": "i1", "text": "hello", "label": "billing", "score": 0.9}]
        built = packet.build(rows)
        self.assertEqual(built, [{"id": "i1", "text": "hello"}])

    def test_build_refuses_an_item_without_text(self):
        with self.assertRaises(ValueError):
            packet.build([{"id": "i1"}])

    def test_audit_catches_injected_label(self):
        problems = packet.audit([{"id": "i1", "text": "t", "label": "billing"}])
        self.assertTrue(any("label" in p for p in problems))

    def test_audit_ignores_a_value_that_mentions_a_label(self):
        # A legal entity really can be named like this; the audit reads keys.
        rows = [{"id": "i1", "text": "SCORE PRIORITY PRIME filed an objection"}]
        self.assertEqual(packet.audit(rows), [])

    def test_canary_fails_as_designed(self):
        problems = packet.canary()
        self.assertTrue(problems, "the leak probe must be able to fail")

    def test_decidability_names_the_missing_evidence(self):
        rows = [{"id": "i1", "text": "t", "country": "PT"}, {"id": "i2", "text": "u", "country": ""}]
        problems = packet.decidability(rows, ("text", "country"))
        self.assertEqual(len(problems), 1)
        self.assertIn("i2", problems[0])

    def test_build_refuses_a_packet_whose_evidence_is_missing(self):
        """The check has to run before the strip, or the packet hides its own defect."""
        rows = [{"id": "i1", "text": "t", "country": "PT"}, {"id": "i2", "text": "u"}]
        with self.assertRaises(ValueError):
            packet.build(rows, evidence=("text", "country"))

    def test_build_with_evidence_still_strips_the_extra_fields(self):
        rows = [{"id": "i1", "text": "t", "country": "PT", "label": "billing"}]
        built = packet.build(rows, evidence=("text", "country"))
        self.assertEqual(built, [{"id": "i1", "text": "t"}])


if __name__ == "__main__":
    unittest.main()
