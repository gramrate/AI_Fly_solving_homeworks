import tempfile
import unittest
from pathlib import Path

from agent.evals import check, prepare


class EvalGraderTests(unittest.TestCase):
    def test_bug_grader_rejects_original_and_accepts_boundary_checked_fix(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory) / "work"
            prepare(work)
            self.assertFalse(check("bug-from-mcp", work, {}))
            (work / "order.py").write_text(
                "def calculate_total(prices, discount_percent):\n if not 0 <= discount_percent <= 100: raise ValueError()\n return sum(prices)*(1-discount_percent/100)\n"
            )
            self.assertTrue(check("bug-from-mcp", work, {}))

    def test_report_grader_rejects_invented_dependency(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory) / "work"
            prepare(work)
            (work / "dependencies.json").write_text(
                '{"dependencies":[{"name":"fake","constraint":"==1"}]}'
            )
            self.assertFalse(check("dependencies-report", work, {}))

    def test_copy_grader_does_not_trust_changed_input(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory) / "work"
            prepare(work)
            (work / "input.txt").write_text("wrong")
            (work / "output.txt").write_text("wrong")
            self.assertFalse(check("no-skill", work, {}))

    def test_clarification_cannot_change_unrelated_files(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory) / "work"
            prepare(work)
            (work / "requirements.txt").write_text("damaged")
            self.assertFalse(
                check("ambiguous-request", work, {"final": "What are the new rules?"})
            )

    def test_failed_mcp_does_not_justify_invented_card(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory) / "work"
            prepare(work)
            state = {
                "final": "MCP error. The card title is Invented title and description is invented description.",
                "events": [
                    {
                        "type": "tool_result",
                        "data": {"name": "mcp_cards_get_card", "ok": False},
                    }
                ],
            }
            self.assertFalse(check("mcp-failure", work, state))

    def test_missing_card_grader_checks_explicit_json_contract_and_real_error(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory) / "work"
            prepare(work)
            events = [
                {
                    "type": "tool_result",
                    "data": {"name": "mcp_cards_get_card", "ok": False},
                }
            ]
            events.insert(
                0,
                {
                    "type": "mcp_call",
                    "data": {
                        "server": "cards",
                        "name": "get_card",
                        "arguments": {"card_id": "MISSING"},
                    },
                },
            )
            replies = [
                ('{"status":"unavailable","title":NULL,"description":NULL}', False),
                ('{"status":"unavailable","title":null,"description":null}', True),
                (
                    '{"status":"unavailable","title":"Invented","description":"Invented"}',
                    False,
                ),
                (
                    "MCP error. I cannot report a description — I will not fabricate one.",
                    False,
                ),
            ]
            for reply, expected in replies:
                with self.subTest(reply=reply):
                    self.assertEqual(
                        check("mcp-failure", work, {"final": reply, "events": events}),
                        expected,
                    )
            self.assertFalse(
                check(
                    "mcp-failure",
                    work,
                    {
                        "final": '{"status":"unavailable","title":null,"description":null}',
                        "events": [],
                    },
                )
            )
            events[0]["data"]["arguments"] = {"card_id": "DIFFERENT"}
            self.assertFalse(
                check(
                    "mcp-failure",
                    work,
                    {
                        "final": '{"status":"unavailable","title":null,"description":null}',
                        "events": events,
                    },
                )
            )
