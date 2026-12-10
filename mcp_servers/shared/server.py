import os
import sys

from mcp.server.fastmcp import FastMCP

from .logging import configure_server_logging


def make_server(name, register_tools):
    configure_server_logging()
    server = FastMCP(
        name, stateless_http=True, json_response=True,
        host=os.environ.get("MCP_HOST", "127.0.0.1"),
        port=int(os.environ.get("MCP_PORT", "8100")),
    )
    register_tools(server)
    return server


def run(server):
    if "--http" in sys.argv:
        if not os.environ.get("ASSISTANT_MCP_SECRET"):
            raise SystemExit("Cần ASSISTANT_MCP_SECRET khi chạy MCP qua HTTP.")
        server.run(transport="streamable-http")
    else:
        server.run(transport="stdio")
