"""OpenAI-compatible Chat Completions client on top of urllib."""
import json
from http.client import HTTPException
import urllib.error
import urllib.request


class LLMError(Exception):
    def __init__(self, message, *, retryable=False):
        super().__init__(message)
        self.retryable = retryable


class ChatClient:
    def __init__(self, cfg: dict):
        self.base = cfg["base_url"].rstrip("/")
        self.url = self.base + "/chat/completions"
        self.api_key = cfg.get("api_key")
        self.model = cfg["model"]
        self.temperature = cfg.get("temperature", 0)
        self.timeout = cfg.get("timeout", 600)

    def _request(self, url: str, body: dict | None = None) -> dict:
        if not self.api_key:
            raise LLMError("API key is empty: set llm.api_key in config.yaml (or OPENAI_API_KEY)")
        req = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(), headers={
            "Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.load(resp)
        except (urllib.error.URLError, OSError, HTTPException, ValueError) as e:
            retryable = (e.code in {408, 429, 500, 502, 503, 504} if isinstance(e, urllib.error.HTTPError)
                         else isinstance(e, (urllib.error.URLError, OSError, HTTPException)))
            raise LLMError(f"request failed: {type(e).__name__}; HTTP {getattr(e, 'code', 'unknown')}",
                           retryable=retryable) from e

    def models(self) -> list[str]:
        return sorted(m["id"] for m in self._request(self.base + "/models").get("data", []))

    def complete(self, messages: list[dict], tools: list[dict]) -> dict:
        data = self._request(self.url, {"model": self.model, "messages": messages, "tools": tools,
                                        "temperature": self.temperature})
        try:
            return {**data["choices"][0]["message"], "_usage": data.get("usage")}
        except (KeyError, IndexError, TypeError) as e:
            raise LLMError("unexpected model response: missing choices/message") from e
