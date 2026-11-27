import unittest

from agent.doctor import diagnose


class DoctorTests(unittest.TestCase):
    def test_repeated_errors_have_evidence_but_repeated_success_is_normal(self):
        events = [
            {
                "id": str(i),
                "run_id": "r1",
                "type": "tool_result",
                "data": {"name": "read_file", "ok": False, "changes": []},
            }
            for i in range(2)
        ]
        findings = diagnose(events)["findings"]
        self.assertEqual(findings[0]["event_ids"], ["0", "1"])
        for e in events:
            e["data"]["ok"] = True
        self.assertEqual(diagnose(events)["findings"], [])

    def test_changed_file_requires_a_later_successful_check(self):
        events = [
            {
                "id": "change",
                "run_id": "r",
                "type": "tool_result",
                "data": {"name": "write_file", "ok": True, "changes": ["order.py"]},
            },
            {"id": "finish", "run_id": "r", "type": "run_finished", "data": {}},
        ]
        self.assertEqual(diagnose(events)["findings"][0]["kind"], "unverified_changes")
        events.insert(
            1,
            {
                "id": "test",
                "run_id": "r",
                "type": "tool_result",
                "data": {"name": "bash", "ok": True, "changes": []},
            },
        )
        self.assertEqual(diagnose(events)["findings"], [])
