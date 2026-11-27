"""Persistent dialogues over independent runtime runs."""

import json
import fcntl
import re
import uuid

from .events import config_secrets, redact, summarize
from .runtime import Agent


class Sessions:
    def __init__(self, deps):
        self.deps = deps
        self.store = deps["store"]
        self.root = self.store.root / "sessions"

    def _path(self, sid):
        if not re.fullmatch(r"[a-f0-9]{32}", sid):
            raise ValueError("invalid session ID")
        return self.root / (sid + ".json")

    def create(self):
        s = {"session_id": uuid.uuid4().hex, "runs": [], "title": "Новая сессия"}
        self.store._write(self._path(s["session_id"]), s)
        return s

    def get(self, sid):
        return json.loads(self._path(sid).read_text())

    def list(self):
        return [json.loads(p.read_text()) for p in sorted(self.root.glob("*.json"))]

    def start(self, sid, prompt, mode=None):
        path = self._path(sid).with_suffix(".lock")
        with path.open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            return self._start_locked(sid, prompt, mode)

    def _start_locked(self, sid, prompt, mode=None):
        if self.deps["cfg"].get("market", {}).get("enabled"):
            from .updates import check_market

            check_market(self.deps["cfg"])
        s = self.get(sid)
        history = []
        if s["runs"]:
            previous = self.store.load(s["runs"][-1])
            if previous["status"] not in {
                "done",
                "failed",
                "budget_exhausted",
                "plan_rejected",
            }:
                raise ValueError("Сначала завершите активный запуск")
            # Only completed dialogue may be carried forward: no dangling tool calls.
            if previous["status"] == "done":
                history = previous["messages"]
            else:
                # Keep conversational turns without replaying incomplete tool exchanges.
                history = [
                    m
                    for m in previous["messages"]
                    if m.get("role") == "user"
                    or m.get("role") == "assistant"
                    and not m.get("tool_calls")
                ]
                history.append(
                    {
                        "role": "system",
                        "content": "Previous run stopped: " + previous["status"],
                    }
                )
        agent = Agent.create(
            prompt,
            mode=mode or self.deps["cfg"].get("mode", "safe"),
            plan_mode=False,
            session_id=sid,
            **self.deps,
        )
        agent.state["messages"] = history + agent.state["messages"]
        agent.save()
        s["runs"].append(agent.state["run_id"])
        if len(s["runs"]) == 1:
            s["title"] = redact(prompt, config_secrets(self.deps["cfg"]))[:80]
        self.store._write(self._path(sid), s)
        return agent

    def events(self, sid):
        return [
            e
            for rid in self.get(sid)["runs"]
            for e in self.store.load(rid).get("events", [])
        ]

    def stats(self, sid):
        return summarize(self.events(sid))
