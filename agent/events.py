"""Persisted run events and API usage accounting."""

import re
import uuid
from collections import Counter
from datetime import UTC, datetime
from typing import Any


def redact(value, secrets=()):
    if isinstance(value, dict):
        return {
            k: "[REDACTED]"
            if k.lower() in {"api_key", "authorization", "password", "token"}
            else redact(v, secrets)
            for k, v in value.items()
        }
    if isinstance(value, list):
        return [redact(v, secrets) for v in value]
    if isinstance(value, str):
        for secret in secrets:
            if secret:
                value = value.replace(secret, "[REDACTED]")
        return re.sub(r"sk-[A-Za-z0-9_-]{12,}", "[REDACTED]", value)
    return value


def append(state, kind, data, secrets=()):
    state.setdefault("events", []).append(
        {
            "id": uuid.uuid4().hex,
            "time": datetime.now(UTC).isoformat(),
            "type": kind,
            "data": redact(data, secrets),
            "session_id": state["session_id"],
            "run_id": state["run_id"],
        }
    )


def summarize(events):
    usage = [e["data"].get("usage") for e in events if e["type"] == "model_response"]
    names = {
        "input_tokens": "prompt_tokens",
        "output_tokens": "completion_tokens",
        "total_tokens": "total_tokens",
    }
    result: dict[str, Any] = {}
    known = 0
    for target, source in names.items():
        values = [
            u[source]
            for u in usage
            if isinstance(u, dict)
            and isinstance(u.get(source), int)
            and not isinstance(u[source], bool)
            and u[source] >= 0
        ]
        result[target] = sum(values) if values else None
        known += len(values)
    requests = sum(e["type"] == "model_request" for e in events)
    result["usage_completeness"] = (
        "complete"
        if usage and known == len(usage) * 3 and len(usage) == requests
        else "partial"
        if known
        else "unknown"
    )
    result["model_requests"] = sum(e["type"] == "model_request" for e in events)
    result["tools"] = dict(
        Counter(e["data"]["name"] for e in events if e["type"] == "tool_call")
    )
    result["skills"] = dict(
        Counter(e["data"]["name"] for e in events if e["type"] == "skill_loaded")
    )
    result["mcp_calls"] = dict(
        Counter(
            e["data"]["server"] + "/" + e["data"]["name"]
            for e in events
            if e["type"] == "mcp_call"
        )
    )
    result["unique_tools"] = len(result["tools"])
    result["unique_skills"] = len(result["skills"])
    return result


def config_secrets(cfg):
    values = [cfg.get("llm", {}).get("api_key", "")]
    for server in cfg.get("mcp_servers", {}).values():
        values.extend(server.get("env", {}).values())
    return [value for value in values if isinstance(value, str) and value]
