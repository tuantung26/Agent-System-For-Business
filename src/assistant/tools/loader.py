from src.assistant.config.mcp_servers import SERVERS
from src.assistant.mcp_client.discovery import discover

from .registry import TOOLS


async def check_registry():
    for server in SERVERS:
        exposed = await discover(server)
        expected = {name for name, tool in TOOLS.items() if tool.server == server}
        if set(exposed) != expected:
            raise RuntimeError(f"MCP registry mismatch for {server}: {set(exposed) ^ expected}")
