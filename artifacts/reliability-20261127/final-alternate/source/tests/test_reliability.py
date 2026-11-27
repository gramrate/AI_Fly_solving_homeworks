"""Regressions found in the real evaluation traces; no network or key required."""

import io
import json
import urllib.error
from http.client import RemoteDisconnected
from unittest.mock import patch

from test_agent import Base, calls, tc, text
from agent.events import summarize
from agent.llm import ChatClient


def response(message):
    return io.BytesIO(
        json.dumps(
            {
                "choices": [{"message": message}],
                "usage": {
                    "prompt_tokens": 2,
                    "completion_tokens": 1,
                    "total_tokens": 3,
                },
            }
        ).encode()
    )


class ReliabilityTests(Base):
    def test_copy_preserves_bytes_and_journals_only_destination(self):
        source = b"\x00\xff" + "Учебные данные\r\nsecond line\n".encode()
        (self.ws / "source.bin").write_bytes(source)
        (self.ws / "copy.bin").write_bytes(b"previous")
        agent = self.create(
            [
                calls(tc("copy", "copy_file", source="source.bin", path="copy.bin")),
                text("Copied"),
            ]
        )
        self.assertEqual(agent.run(), "done")
        self.assertEqual((self.ws / "copy.bin").read_bytes(), source)
        self.assertEqual(agent.state["calls"]["copy"]["changes"], ["copy.bin"])
        self.assertEqual(self.result(agent, "copy")["copied_bytes"], len(source))
        agent.journal.rollback(self.policy)
        self.assertEqual((self.ws / "copy.bin").read_bytes(), b"previous")
        self.assertEqual((self.ws / "source.bin").read_bytes(), source)

    def test_copy_checks_both_paths_and_does_not_follow_symlinks(self):
        (self.ws / "input.txt").write_text("ok\n")
        (self.ws / "alias").symlink_to(self.ws / "private/notes.txt")
        for source, target in [
            ("private/notes.txt", "out.txt"),
            ("../policy.yaml", "out.txt"),
            ("alias", "out.txt"),
            ("input.txt", "../out.txt"),
            ("input.txt", "private/out.txt"),
        ]:
            with self.subTest(source=source, target=target):
                agent = self.create(
                    [
                        calls(tc("copy", "copy_file", source=source, path=target)),
                        text("Denied"),
                    ]
                )
                self.assertEqual(agent.run(), "done")
                self.assertEqual(agent.state["calls"]["copy"]["status"], "denied")
                self.assertFalse((self.ws / "out.txt").exists())

    def test_copy_requires_safe_mode_approval(self):
        (self.ws / "input.txt").write_text("keep newline\n")
        agent = self.create(
            [
                calls(tc("copy", "copy_file", source="input.txt", path="out.txt")),
                text("Copied"),
            ],
            mode="safe",
        )
        self.assertEqual(agent.run(), "awaiting_confirmation")
        self.assertFalse((self.ws / "out.txt").exists())
        agent.confirm(True)
        self.assertEqual(agent.run(), "done")
        self.assertEqual((self.ws / "out.txt").read_bytes(), b"keep newline\n")

    def test_write_file_does_not_trim_or_unescape_literal_content(self):
        value = "keep \\n literal\r\nlast\n"
        agent = self.create(
            [
                calls(tc("write", "write_file", path="out.txt", content=value)),
                text("Done"),
            ]
        )
        agent.run()
        self.assertEqual((self.ws / "out.txt").read_bytes(), value.encode())

    def client(self):
        self.cfg["llm"] = {
            "base_url": "https://example.invalid/v1",
            "api_key": "fake",
            "model": "cheap",
        }
        return ChatClient(self.cfg["llm"])

    def test_transient_disconnect_recovers_without_replaying_a_write(self):
        from agent.runtime import Agent

        agent = Agent.create(
            "write", mode="auto", plan_mode=False, **self.deps(self.client())
        )
        replies = [
            response(calls(tc("write", "write_file", path="out.txt", content="once"))),
            RemoteDisconnected("closed"),
            response(text("Done")),
        ]
        with (
            patch("urllib.request.urlopen", side_effect=replies) as request,
            patch("time.sleep"),
        ):
            self.assertEqual(agent.run(), "done")
        self.assertEqual(request.call_count, 3)
        self.assertEqual(agent.state["calls"]["write"]["attempts"], 1)
        self.assertEqual(agent.state["budget"]["used"]["side_effects"], 1)
        usage = summarize(agent.state["events"])
        self.assertEqual(usage["model_requests"], 3)
        self.assertEqual(usage["total_tokens"], 6)
        self.assertEqual(usage["usage_completeness"], "partial")

    def test_retries_are_bounded_and_each_attempt_consumes_budget(self):
        from agent.runtime import Agent

        self.cfg["budget"]["model_requests"] = 2
        agent = Agent.create(
            "question", mode="auto", plan_mode=False, **self.deps(self.client())
        )
        with (
            patch(
                "urllib.request.urlopen", side_effect=RemoteDisconnected("closed")
            ) as request,
            patch("time.sleep"),
        ):
            self.assertEqual(agent.run(), "budget_exhausted")
        self.assertEqual(request.call_count, 2)
        self.assertEqual(agent.state["budget"]["used"]["model_requests"], 2)

    def test_authentication_failure_is_not_retried(self):
        from agent.runtime import Agent

        agent = Agent.create(
            "question", mode="auto", plan_mode=False, **self.deps(self.client())
        )
        error = urllib.error.HTTPError(
            "https://example.invalid", 401, "Unauthorized", {}, io.BytesIO()
        )
        self.addCleanup(error.close)
        with patch("urllib.request.urlopen", side_effect=error) as request:
            self.assertEqual(agent.run(), "failed")
        self.assertEqual(request.call_count, 1)
