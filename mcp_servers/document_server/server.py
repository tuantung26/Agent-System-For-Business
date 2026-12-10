from mcp_servers.shared.server import make_server, run
from .config import NAME
from .resources import register_resources
from .tools import register_tools

mcp = make_server(NAME, register_tools)
register_resources(mcp)

if __name__ == "__main__":
    run(mcp)
