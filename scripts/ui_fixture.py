"""Local synthetic UI fixture: python -m scripts.ui_fixture (no key or LLM).

Exercise long transcript scrolling, asynchronous answers, code drafts and approvals.
The fixture binds only to localhost:8766 and never changes project files.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock, Timer
from urllib.parse import urlparse

STATIC = Path(__file__).resolve().parents[1] / "agent/static"
LOCK = Lock()
STATE = {
    "busy": False,
    "error": "",
    "model": "deepseek-v4.1-flash",
    "models": [{"id": "deepseek-v4.1-flash", "coefficient": 0.2}],
    "provider": "Синтетическая проверка, без LLM",
    "sessions": [{"session_id": "fixture", "title": "Синтетический длинный диалог"}],
    "settings": {
        "market": {"source": "v1", "enabled": False, "auto_update": False},
        "mcp_servers": {},
    },
    "skills": {},
    "disabled_skills": [],
    "market": [],
    "market_error": "",
    "updates": [],
    "candidates": [],
    "evaluation_progress": [],
    "evaluations": [],
    "events": [],
    "stats": None,
    "run_stats": None,
    "run": {"run_id": "fixture-run", "status": "done", "calls": {}, "messages": []},
    "dialogue": [
        {
            "role": "assistant",
            "content": f"Синтетическое сообщение {i}.\n\n```python\ndef example_{i}():\n    return {i}\n```\nТекст для проверки длинной истории.",
        }
        for i in range(1, 31)
    ],
}


def finish(text):
    with LOCK:
        STATE["busy"] = False
        if "подтверждение" in text.lower():
            STATE["run"]["status"] = "awaiting_confirmation"
            STATE["run"]["calls"] = {
                "fixture-call": {
                    "id": "fixture-call",
                    "name": "write_file",
                    "args": {"path": "synthetic-only.txt", "content": "not executed"},
                    "status": "awaiting_confirmation",
                }
            }
        else:
            STATE["run"]["status"] = "done"
            STATE["dialogue"].append(
                {
                    "role": "assistant",
                    "content": 'Новый синтетический ответ.\n\n```json\n{"ready": true}\n```',
                }
            )


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, data, mime="application/json"):
        raw = (
            data
            if isinstance(data, bytes)
            else json.dumps(data, ensure_ascii=False).encode()
        )
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/state":
            with LOCK:
                self.send(STATE)
        elif path in ["/", "/app.js", "/style.css"]:
            filename = "index.html" if path == "/" else path[1:]
            self.send(
                (STATIC / filename).read_bytes(),
                {
                    "index.html": "text/html",
                    "app.js": "text/javascript",
                    "style.css": "text/css",
                }[filename],
            )
        else:
            self.send_error(404)

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if data["action"] == "message":
            with LOCK:
                STATE["dialogue"].append({"role": "user", "content": data["text"]})
                STATE["busy"] = True
                STATE["run"]["status"] = "running"
            Timer(5, finish, args=(data["text"],)).start()
        elif data["action"] in ["approve", "deny"]:
            with LOCK:
                STATE["run"]["status"] = "done"
                STATE["run"]["calls"] = {}
        self.send({"accepted": True})


if __name__ == "__main__":
    print("Synthetic UI fixture: http://127.0.0.1:8766/?session=fixture", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8766), Handler).serve_forever()
