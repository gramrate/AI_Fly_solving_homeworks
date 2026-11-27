"""Local UI backed by the same session/runtime service as the CLI."""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

import yaml

from .__main__ import deps
from .config import load_config
from .doctor import diagnose
from .evals import run_suite
from .events import config_secrets, redact
from .market import Market
from .runtime import Agent
from .sessions import Sessions
from .skills import discover
from .updates import check_market


class Workbench:
    def __init__(self, config):
        self.config_path = Path(config).resolve()
        self.cfg = load_config(config)
        self.sessions = Sessions(deps(self.cfg))
        self.lock = threading.Lock()
        self.busy = False
        self.error = None
        if self.cfg.get("market", {}).get("enabled"):
            self.background(lambda: check_market(self.cfg))

    def background(self, action):
        with self.lock:
            if self.busy:
                raise ValueError("Дождитесь завершения текущей операции")
            self.busy = True
            self.error = None

        def run():
            try:
                action()
            except Exception as exc:
                self.error = redact(str(exc), config_secrets(self.cfg))
            finally:
                with self.lock:
                    self.busy = False

        threading.Thread(target=run, daemon=True).start()

    def snapshot(self, sid):
        result = {
            "sessions": self.sessions.list(),
            "busy": self.busy,
            "error": self.error,
        }
        catalog = Path(__file__).resolve().parent.parent / "basisweb-models.json"
        result["models"] = [
            m for m in json.loads(catalog.read_text())["models"] if m["kind"] == "text"
        ]
        result["model"] = self.cfg["llm"]["model"]
        result["provider"] = self.cfg["llm"]["base_url"]
        result["settings"] = {
            "mode": self.cfg["mode"],
            "market": self.cfg.get("market", {}),
            "mcp_servers": {
                name: {k: v for k, v in server.items() if k != "env"}
                for name, server in self.cfg.get("mcp_servers", {}).items()
            },
        }
        result["skills"] = (
            discover(self.cfg["skills_dir"])[0] if self.cfg.get("skills_dir") else {}
        )
        result["disabled_skills"] = self.cfg.get("disabled_skills", [])
        result["market"] = []
        if self.cfg.get("market", {}).get("source"):
            try:
                result["market"] = Market(
                    self.cfg["market"]["source"], self.cfg["skills_dir"]
                ).status()
            except (OSError, ValueError) as exc:
                result["market_error"] = str(exc)
        result["candidates"] = []
        if self.cfg.get("skills_dir"):
            for candidate in Path(self.cfg["skills_dir"]).glob(
                ".candidates/*/version.json"
            ):
                meta = json.loads(candidate.read_text())
                result["candidates"].append(
                    {
                        "name": meta["name"],
                        "version": meta["version"],
                        "sha256": meta["sha256"],
                    }
                )
        result["updates"] = []
        check_file = Path(self.cfg["runs_dir"]) / "market-check.json"
        result["market_check"] = (
            json.loads(check_file.read_text()) if check_file.exists() else None
        )
        for report in Path(self.cfg["runs_dir"]).glob("updates/*/*/decision.json"):
            result["updates"].append(json.loads(report.read_text()))
        for report in (self.config_path.parent / "artifacts").glob("*/decision.json"):
            result["updates"].append(json.loads(report.read_text()))
        result["evaluations"] = []
        result["evaluation_progress"] = []
        for manifest in (self.config_path.parent / "artifacts").rglob("manifest.json"):
            metadata = json.loads(manifest.read_text())
            if "cases" in metadata and "trials" in metadata:
                result["evaluation_progress"].append(
                    {
                        "name": str(
                            manifest.parent.relative_to(
                                self.config_path.parent / "artifacts"
                            )
                        ),
                        "completed": len(list(manifest.parent.glob("*/result.json"))),
                        "total": len(metadata["cases"])
                        * metadata["trials"]
                        * len(metadata["versions"]),
                    }
                )
        for report in (self.config_path.parent / "artifacts").rglob("summary.md"):
            result["evaluations"].append(
                {
                    "name": str(
                        report.parent.relative_to(self.config_path.parent / "artifacts")
                    ),
                    "summary": report.read_text(),
                    "url": "/reports/"
                    + str(report.relative_to(self.config_path.parent / "artifacts")),
                    "trials": json.loads((report.parent / "results.json").read_text())
                    if (report.parent / "results.json").exists()
                    else [],
                }
            )
        if sid:
            session = self.sessions.get(sid)
            result["session"] = session
            result["dialogue"] = []
            for rid in session["runs"]:
                saved = self.sessions.store.load(rid)
                result["dialogue"].append({"role": "user", "content": saved["task"], "run_id": rid})
                answer = saved.get("final") or next(
                    (
                        m.get("content")
                        for m in reversed(saved["messages"])
                        if m["role"] == "assistant" and m.get("content")
                    ),
                    None,
                )
                if answer:
                    result["dialogue"].append({"role": "assistant", "content": answer, "run_id": rid})
            result["events"] = self.sessions.events(sid)
            result["stats"] = self.sessions.stats(sid)
            result["doctor"] = diagnose(result["events"])
            if session["runs"]:
                result["run"] = self.sessions.store.load(session["runs"][-1])
                from .events import summarize

                result["run_stats"] = summarize(result["run"].get("events", []))
        return result

    def action(self, data):
        action = data["action"]
        if action == "create":
            return self.sessions.create()
        if action == "settings":
            with self.lock:
                if self.busy:
                    raise ValueError("Дождитесь завершения операции")
                saved = yaml.safe_load(self.config_path.read_text())
                mode = data.get("mode", saved.get("mode", "auto"))
                if mode not in {"safe", "auto"}:
                    raise ValueError("Неизвестный режим подтверждений")
                saved["mode"] = mode
                saved["market"] = {
                    **saved.get("market", {}),
                    "enabled": bool(data.get("market_enabled")),
                    "auto_update": bool(data.get("auto_update")),
                }
                source = data.get("source", "v1")
                if source not in {"v1", "v2"}:
                    raise ValueError("Неизвестный каталог")
                saved["market"]["source"] = str(
                    self.config_path.parent / "marketplace" / source
                )
                saved["skills_dir"] = str(self.config_path.parent / "skills")
                allowed = {m["id"] for m in self.snapshot(None)["models"]}
                if data["model"] not in allowed:
                    raise ValueError("Неизвестная модель")
                saved["llm"]["model"] = data["model"]
                if "mcp_servers" in data:
                    servers = data["mcp_servers"]
                    if not isinstance(servers, dict):
                        raise ValueError("MCP: ожидается объект серверов")
                    for server in servers.values():
                        if not isinstance(server, dict) or not isinstance(
                            server.get("command"), str
                        ):
                            raise ValueError("MCP: укажите command")
                        if not isinstance(server.get("args", []), list) or not all(
                            isinstance(a, str) for a in server.get("args", [])
                        ):
                            raise ValueError("MCP: args должен быть массивом строк")
                        if server.get("env"):
                            raise ValueError(
                                "Секреты env задаются только в локальном config.yaml"
                            )
                    for name, server in servers.items():
                        old = saved.get("mcp_servers", {}).get(name, {})
                        if (
                            old.get("env")
                            and server.get("command") == old.get("command")
                            and server.get("args", []) == old.get("args", [])
                        ):
                            server["env"] = old["env"]
                    saved["mcp_servers"] = servers
                if "disabled_skills" in data:
                    if not isinstance(data["disabled_skills"], list) or not all(
                        isinstance(n, str) for n in data["disabled_skills"]
                    ):
                        raise ValueError("Некорректный список скиллов")
                    saved["disabled_skills"] = data["disabled_skills"]
                temporary = self.config_path.with_suffix(".tmp")
                temporary.touch(mode=0o600)
                temporary.write_text(yaml.safe_dump(saved, allow_unicode=True))
                temporary.replace(self.config_path)
                self.cfg = load_config(str(self.config_path))
                self.sessions = Sessions(deps(self.cfg))
            return {"saved": True}
        if action in {"install", "rollback", "market-check", "eval"}:

            def maintenance():
                if action == "eval":
                    run_suite(self.cfg, self.config_path.parent / "artifacts/eval-ui")
                elif action == "market-check":
                    check_market(self.cfg)
                else:
                    market = Market(
                        self.cfg["market"]["source"], self.cfg["skills_dir"]
                    )
                    if action == "install":
                        if (market.installed / data["name"] / "SKILL.md").exists():
                            raise ValueError(
                                "Обновление выполняется через проверку маркета"
                            )
                        market.install(data["name"])
                    else:
                        market.rollback(data["name"])

            self.background(maintenance)
            return {"accepted": True}
        sid = data["session_id"]
        if action == "message":
            if not isinstance(data.get("text"), str) or not data["text"].strip():
                raise ValueError("Введите сообщение")
            allowed = {m["id"] for m in self.snapshot(None)["models"]}
            model = data.get("model", self.cfg["llm"]["model"])
            if model not in allowed:
                raise ValueError("Выберите модель из каталога")

            def message():
                config = {**self.cfg, "llm": {**self.cfg["llm"], "model": model}}
                sessions = Sessions(deps(config))
                agent = sessions.start(sid, data["text"])
                agent.run()

            self.background(message)
        elif action in {"approve", "deny", "resume"}:

            def decide():
                saved = self.sessions.get(sid)
                if not saved["runs"] or data.get("run_id") != saved["runs"][-1]:
                    raise ValueError(
                        "Запуск изменился. Обновите страницу перед решением."
                    )
                agent = Agent.load(saved["runs"][-1], **deps(self.cfg))
                if action == "resume":
                    agent.run()
                    return
                if agent.state["status"] == "awaiting_plan_approval":
                    if data.get("call_id") != "plan":
                        raise ValueError("План изменился. Обновите страницу.")
                    agent.decide_plan(action == "approve")
                else:
                    pending = next(
                        (
                            c["id"]
                            for c in agent.state["calls"].values()
                            if c["status"] == "awaiting_confirmation"
                        ),
                        None,
                    )
                    if pending is None or data.get("call_id") != pending:
                        raise ValueError(
                            "Действие изменилось. Проверьте новые параметры."
                        )
                    agent.confirm(action == "approve")
                agent.run()

            self.background(decide)
        else:
            raise ValueError("Неизвестное действие")
        return {"accepted": True}


def serve(config="config.yaml", port=8765):
    service = Workbench(config)
    static = Path(__file__).parent / "static"

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send(self, status, data, content_type="application/json"):
            payload = (
                data
                if isinstance(data, bytes)
                else json.dumps(data, ensure_ascii=False).encode()
            )
            self.send_response(status)
            self.send_header("Content-Type", content_type + "; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(payload)

        def valid_host(self):
            return self.headers.get("Host") in {
                f"127.0.0.1:{port}",
                f"localhost:{port}",
            }

        def do_GET(self):
            if not self.valid_host():
                return self.send(403, {"error": "Invalid host"})
            url = urlparse(self.path)
            if url.path == "/api/state":
                try:
                    self.send(
                        200,
                        service.snapshot(parse_qs(url.query).get("session", [None])[0]),
                    )
                except (ValueError, FileNotFoundError):
                    self.send(400, {"error": "Сессия не найдена"})
            elif url.path.startswith("/reports/"):
                root = service.config_path.parent / "artifacts"
                requested = root / unquote(url.path.removeprefix("/reports/"))
                if (
                    not requested.resolve().is_relative_to(root.resolve())
                    or requested.suffix not in {".json", ".jsonl", ".md"}
                    or not requested.is_file()
                ):
                    return self.send(404, {"error": "Отчёт не найден"})
                self.send(200, requested.read_bytes(), "text/plain")
            elif url.path in {"/", "/app.js", "/style.css"}:
                name = "index.html" if url.path == "/" else url.path[1:]
                mime = {
                    "index.html": "text/html",
                    "app.js": "text/javascript",
                    "style.css": "text/css",
                }[name]
                self.send(200, (static / name).read_bytes(), mime)
            else:
                self.send(404, {"error": "Страница не найдена"})

        def do_POST(self):
            if not self.valid_host() or self.headers.get("X-Workbench") != "1":
                return self.send(403, {"error": "Invalid origin"})
            if self.headers.get("Origin") not in {
                None,
                f"http://localhost:{port}",
                f"http://127.0.0.1:{port}",
            }:
                return self.send(403, {"error": "Invalid origin"})
            if self.path != "/api/action":
                return self.send(404, {"error": "Unknown endpoint"})
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if size < 1 or size > 100000:
                    raise ValueError("Неверный размер запроса")
                self.send(200, service.action(json.loads(self.rfile.read(size))))
            except (ValueError, KeyError, FileNotFoundError) as exc:
                self.send(400, {"error": redact(str(exc))})

    print(f"http://127.0.0.1:{port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    serve(args.config, args.port)
