"""Synchronous adapter for official MCP SDK stdio connections."""

import asyncio
import os
import re
from datetime import timedelta

from jsonschema import Draft202012Validator
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from .tools import Tool


async def exchange(config, name=None, arguments=None):
    env = {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    env.update(config.get("env", {}))
    params = StdioServerParameters(
        command=config["command"], args=config.get("args", []), env=env
    )
    async with asyncio.timeout(config.get("timeout", 15)):
        async with (
            stdio_client(params) as (read, write),
            ClientSession(
                read,
                write,
                read_timeout_seconds=timedelta(seconds=config.get("timeout", 15)),
            ) as session,
        ):
            await session.initialize()
            if name is None:
                listing = await session.list_tools()
                return [t.model_dump() for t in listing.tools]
            response = await session.call_tool(name, arguments or {})
            result = response.model_dump()
            if response.isError:
                result["error"] = "MCP tool returned an error"
            return result


class MCPTools:
    def __init__(self, configs):
        self.configs = configs
        self.routes = {}
        self.errors = []

    def discover(self):
        tools = {}
        for server, config in self.configs.items():
            if not re.fullmatch("[a-zA-Z0-9_-]+", server):
                raise ValueError("invalid MCP server name")
            try:
                for item in asyncio.run(exchange(config)):
                    Draft202012Validator.check_schema(item["inputSchema"])
                    name = item["name"]
                    if name not in config.get("allow_tools", []):
                        continue
                    key = f"mcp_{server}_{name}"
                    if key in tools:
                        raise ValueError("MCP tool alias collision")
                    if len(key) > 64 or not re.fullmatch("[a-zA-Z0-9_-]+", key):
                        raise ValueError("MCP tool name cannot be exposed to model")
                    # Unknown external tools are conservatively treated as writes.
                    kind = (
                        "read" if name in config.get("read_only_tools", []) else "write"
                    )
                    tools[key] = Tool(
                        key,
                        kind,
                        item.get("description") or name,
                        item["inputSchema"],
                        False,
                    )
                    self.routes[key] = (server, name)
            except Exception as exc:
                self.errors.append({"server": server, "error": type(exc).__name__})
        return tools

    def call(self, key, arguments):
        server, name = self.routes[key]
        config = self.configs[server]
        if name not in config.get("allow_tools", []):
            return {"error": "MCP tool denied"}
        try:
            return asyncio.run(exchange(config, name, arguments))
        except Exception as exc:
            return {"error": type(exc).__name__, "server": server, "tool": name}
