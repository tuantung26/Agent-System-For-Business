import os
from secrets import token_urlsafe

# For stdio the API passes this process-local key to its MCP children.
MCP_SECRET = os.environ.get("ASSISTANT_MCP_SECRET") or token_urlsafe(32)
