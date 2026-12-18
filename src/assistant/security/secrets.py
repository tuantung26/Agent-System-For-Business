import os
from secrets import token_urlsafe

from src.assistant.config.settings import IS_PRODUCTION

# For stdio the API passes this key to its MCP children. Production must inject it.
MCP_SECRET = os.environ.get("ASSISTANT_MCP_SECRET")
if not MCP_SECRET:
    if IS_PRODUCTION:
        raise RuntimeError("ASSISTANT_MCP_SECRET is required in production.")
    MCP_SECRET = token_urlsafe(32)
