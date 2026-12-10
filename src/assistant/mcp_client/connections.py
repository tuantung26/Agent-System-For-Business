import os
import sys
from contextlib import asynccontextmanager

from mcp import StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client
from mcp_servers.shared.clients.http import external_client

from src.assistant.config.mcp_servers import SERVERS
from src.assistant.config.settings import DB_PATH, MODEL_CACHE, ROOT
from src.assistant.security.secrets import MCP_SECRET


@asynccontextmanager
async def connect_to_server(server):
    url = os.environ.get(f"ASSISTANT_MCP_{server.upper()}_URL")
    if url:
        async with external_client(url, timeout=20) as client:
            async with streamable_http_client(url, http_client=client) as streams:
                yield streams
        return
    parameters = StdioServerParameters(
        command=sys.executable, args=["-m", SERVERS[server]], cwd=str(ROOT),
        env={
            "ASSISTANT_DB_PATH": str(DB_PATH),
            "ASSISTANT_MODEL_CACHE": str(MODEL_CACHE),
            "ASSISTANT_MCP_SECRET": MCP_SECRET,
            "PYTHONUTF8": "1",
        },
    )
    async with stdio_client(parameters) as streams:
        yield streams
