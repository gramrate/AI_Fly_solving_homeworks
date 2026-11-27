from test_agent import Base, ScriptedLLM, text

from agent.sessions import Sessions


class SessionTests(Base):
    def test_followup_retains_dialogue_and_reports_usage(self):
        first = text("Первый ответ")
        first["_usage"] = {
            "prompt_tokens": 12,
            "completion_tokens": 3,
            "total_tokens": 15,
        }
        second = text("Уточнение")
        second["_usage"] = {
            "prompt_tokens": 20,
            "completion_tokens": 4,
            "total_tokens": 24,
        }
        llm = ScriptedLLM([first, second])
        sessions = Sessions(self.deps(llm))
        sid = sessions.create()["session_id"]
        a = sessions.start(sid, "Первый вопрос")
        a.run()
        b = Sessions(self.deps(llm)).start(sid, "Уточни")
        b.run()
        self.assertNotEqual(a.state["run_id"], b.state["run_id"])
        self.assertTrue(
            any(m.get("content") == "Первый ответ" for m in llm.requests[-1])
        )
        stats = sessions.stats(sid)
        self.assertEqual(stats["input_tokens"], 32)
        self.assertEqual(stats["output_tokens"], 7)
        self.assertEqual(stats["total_tokens"], 39)
        self.assertEqual(stats["usage_completeness"], "complete")
        events = sessions.events(sid)
        self.assertEqual(len({e["id"] for e in events}), len(events))
        self.assertTrue(all(e["session_id"] == sid for e in events))

    def test_missing_usage_is_unknown(self):
        sessions = Sessions(self.deps(ScriptedLLM([text("OK")])))
        sid = sessions.create()["session_id"]
        sessions.start(sid, "Привет").run()
        self.assertIsNone(sessions.stats(sid)["total_tokens"])
        self.assertEqual(sessions.stats(sid)["usage_completeness"], "unknown")

    def test_cannot_start_followup_while_run_is_active(self):
        sessions = Sessions(self.deps(ScriptedLLM([])))
        sid = sessions.create()["session_id"]
        sessions.start(sid, "Первый")
        with self.assertRaises(ValueError):
            sessions.start(sid, "Второй")

    def test_model_error_is_saved_and_followup_can_start(self):
        from agent.llm import LLMError

        class Broken:
            def complete(self, messages, tools):
                raise LLMError("unavailable")

        sessions = Sessions(self.deps(Broken()))
        sid = sessions.create()["session_id"]
        agent = sessions.start(sid, "Первый вопрос")
        self.assertEqual(agent.run(), "failed")
        followup = Sessions(self.deps(ScriptedLLM([text("OK")]))).start(sid, "Ещё раз")
        self.assertEqual(followup.run(), "done")
        self.assertTrue(
            any(m.get("content") == "Первый вопрос" for m in followup.state["messages"])
        )

    def test_unanswered_request_makes_usage_partial(self):
        from agent.events import summarize

        events = [
            {"type": "model_request", "data": {}},
            {
                "type": "model_response",
                "data": {
                    "usage": {
                        "prompt_tokens": 10,
                        "completion_tokens": 2,
                        "total_tokens": 12,
                    }
                },
            },
            {"type": "model_request", "data": {}},
        ]
        self.assertEqual(summarize(events)["usage_completeness"], "partial")

    def test_resume_pins_settings_and_policy_of_original_run(self):
        from agent.runtime import Agent

        agent = self.create([], task="Keep settings")
        self.cfg["limits"]["bash_timeout"] = 1
        self.cfg["require_verification"] = True
        self.policy.allow_cmds.append("unexpected-command")
        resumed = Agent.load(agent.state["run_id"], **self.deps(ScriptedLLM([])))
        self.assertEqual(resumed.cfg["limits"]["bash_timeout"], 30)
        self.assertFalse(resumed.cfg.get("require_verification", False))
        self.assertNotIn("unexpected-command", resumed.policy.allow_cmds)

    def test_stale_confirmation_cannot_overwrite_finished_run(self):
        from agent.runtime import Agent, UserError
        from test_agent import calls, tc

        agent = self.create(
            [calls(tc("w", "write_file", path="out.txt", content="ok")), text("Done")],
            mode="safe",
        )
        agent.run()
        stale = Agent.load(agent.state["run_id"], **self.deps(ScriptedLLM([])))
        agent.confirm(True)
        agent.run()
        with self.assertRaises(UserError):
            stale.confirm(False)
        self.assertEqual(self.store.load(agent.state["run_id"])["status"], "done")

    def test_resuming_different_provider_does_not_forward_new_key(self):
        from agent.llm import ChatClient
        from agent.runtime import Agent, UserError

        self.cfg["llm"] = {
            "base_url": "https://old.invalid/v1",
            "api_key": "old-secret",
            "model": "old",
        }
        agent = self.create([])
        self.cfg["llm"] = {
            "base_url": "https://new.invalid/v1",
            "api_key": "new-secret",
            "model": "new",
        }
        with self.assertRaises(UserError):
            Agent.load(agent.state["run_id"], **self.deps(ChatClient(self.cfg["llm"])))

    def test_disconnected_provider_is_a_saved_failure(self):
        from unittest.mock import patch
        from http.client import RemoteDisconnected
        from agent.llm import ChatClient

        self.cfg["llm"] = {
            "base_url": "https://example.invalid/v1",
            "api_key": "fake",
            "model": "cheap",
        }
        sessions = Sessions(self.deps(ChatClient(self.cfg["llm"])))
        sid = sessions.create()["session_id"]
        agent = sessions.start(sid, "test")
        with patch("urllib.request.urlopen", side_effect=RemoteDisconnected("closed")):
            self.assertEqual(agent.run(), "failed")
        self.assertEqual(sessions.stats(sid)["usage_completeness"], "unknown")
