import json

import yaml
from test_agent import Base

from agent.web import Workbench


class WebTests(Base):
    def config(self):
        cfg = {
            **self.cfg,
            "llm": {
                "base_url": "https://example.invalid/v1",
                "api_key": "fake-secret-value",
                "model": "deepseek-v4.1-flash",
            },
            "policy": str(self.tmp / "policy.yaml"),
            "runs_dir": str(self.tmp / "runs"),
            "mcp_servers": {
                "test": {
                    "command": "python",
                    "env": {"SERVICE_SECRET": "secret-env-value"},
                }
            },
        }
        path = self.tmp / "config.yaml"
        path.write_text(yaml.safe_dump(cfg))
        return path

    def test_snapshot_excludes_mcp_environment_and_key(self):
        service = Workbench(self.config())
        value = json.dumps(service.snapshot(None))
        self.assertNotIn("secret-env-value", value)
        self.assertNotIn("fake-secret-value", value)
        self.assertNotIn("SERVICE_SECRET", value)

    def test_settings_preserve_existing_mcp_secret_without_returning_it(self):
        path = self.config()
        service = Workbench(path)
        data = {
            "action": "settings",
            "model": "deepseek-v4.1-flash",
            "source": "v1",
            "market_enabled": False,
            "auto_update": False,
            "mcp_servers": {"test": {"command": "python"}},
        }
        service.action(data)
        cfg = yaml.safe_load(path.read_text())
        self.assertEqual(
            cfg["mcp_servers"]["test"]["env"]["SERVICE_SECRET"], "secret-env-value"
        )
        self.assertNotIn("secret-env-value", json.dumps(service.snapshot(None)))

    def test_report_paths_follow_external_config_directory(self):
        report = self.tmp / "artifacts/custom/summary.md"
        report.parent.mkdir(parents=True)
        report.write_text("custom report")
        service = Workbench(self.config())
        self.assertEqual(
            service.snapshot(None)["evaluations"],
            [
                {
                    "name": "custom",
                    "summary": "custom report",
                    "url": "/reports/custom/summary.md",
                    "trials": [],
                }
            ],
        )

    def test_stale_call_id_cannot_approve_a_different_action(self):
        from test_agent import ScriptedLLM, calls, tc
        from agent.sessions import Sessions

        service = Workbench(self.config())
        service.cfg["mcp_servers"] = {}
        sessions = Sessions(
            self.deps(
                ScriptedLLM(
                    [
                        calls(
                            tc("current", "write_file", path="out.txt", content="value")
                        )
                    ]
                )
            )
        )
        sid = sessions.create()["session_id"]
        agent = sessions.start(sid, "write", mode="safe")
        agent.run()
        service.background = lambda operation: operation()
        with self.assertRaisesRegex(ValueError, "Действие изменилось"):
            service.action(
                {
                    "action": "approve",
                    "session_id": sid,
                    "run_id": agent.state["run_id"],
                    "call_id": "previous",
                }
            )
        self.assertFalse((self.ws / "out.txt").exists())

    def test_execution_mode_is_saved_and_invalid_modes_are_rejected(self):
        path = self.config()
        service = Workbench(path)
        data = {
            "action": "settings",
            "model": "deepseek-v4.1-flash",
            "source": "v1",
            "mode": "auto",
        }
        service.action(data)
        self.assertEqual(Workbench(path).snapshot(None)["settings"]["mode"], "auto")
        original = path.read_bytes()
        with self.assertRaisesRegex(ValueError, "режим"):
            service.action({**data, "mode": "unrestricted"})
        self.assertEqual(path.read_bytes(), original)

    def test_dialogue_and_tool_events_remain_linked_after_reload(self):
        from test_agent import ScriptedLLM, calls, tc, text
        from agent.sessions import Sessions

        service = Workbench(self.config())
        sessions = Sessions(
            self.deps(
                ScriptedLLM(
                    [calls(tc("read", "read_file", path="order.py")), text("Read")]
                )
            )
        )
        sid = sessions.create()["session_id"]
        run = sessions.start(sid, "Inspect file")
        run.run()
        snapshot = Workbench(service.config_path).snapshot(sid)
        self.assertEqual(
            [m["run_id"] for m in snapshot["dialogue"]], [run.state["run_id"]] * 2
        )
        events = [
            e for e in snapshot["events"] if e["type"] in ["tool_call", "tool_result"]
        ]
        self.assertEqual([e["type"] for e in events], ["tool_call", "tool_result"])
        self.assertTrue(all(e["run_id"] == run.state["run_id"] for e in events))
