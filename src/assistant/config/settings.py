import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DB_PATH = Path(os.environ.get("ASSISTANT_DB_PATH", ROOT / ".demo/assistant.sqlite3")).resolve()
MODEL_CACHE = Path(os.environ.get("ASSISTANT_MODEL_CACHE", ROOT / ".demo/models")).resolve()
WEB_ORIGIN = os.environ.get("ASSISTANT_WEB_ORIGIN", "http://localhost:3000")
ENVIRONMENT = os.environ.get("ASSISTANT_ENVIRONMENT", "development").lower()
IS_PRODUCTION = ENVIRONMENT == "production"
MAX_AGENT_STEPS = int(os.environ.get("ASSISTANT_MAX_AGENT_STEPS", "6"))
LOGIN_LIMIT = int(os.environ.get("ASSISTANT_LOGIN_LIMIT", "60"))
LOGIN_WINDOW_SECONDS = int(os.environ.get("ASSISTANT_LOGIN_WINDOW_SECONDS", "60"))
SESSION_TTL_SECONDS = int(os.environ.get("ASSISTANT_SESSION_TTL_SECONDS", "28800"))
APPROVAL_TTL_SECONDS = int(os.environ.get("ASSISTANT_APPROVAL_TTL_SECONDS", "900"))


def validate_settings():
    if MAX_AGENT_STEPS < 1 or LOGIN_LIMIT < 1 or LOGIN_WINDOW_SECONDS < 1:
        raise RuntimeError("Agent và login limits phải lớn hơn 0.")
    if SESSION_TTL_SECONDS < 1 or APPROVAL_TTL_SECONDS < 1:
        raise RuntimeError("Session và approval TTL phải lớn hơn 0.")
    if IS_PRODUCTION:
        if WEB_ORIGIN.startswith("http://localhost"):
            raise RuntimeError("Production phải cấu hình ASSISTANT_WEB_ORIGIN.")
        if not os.environ.get("ASSISTANT_MCP_SECRET"):
            raise RuntimeError("Production phải cấu hình ASSISTANT_MCP_SECRET.")
        if not os.environ.get("ASSISTANT_POSTGRES_URL"):
            raise RuntimeError("Production phải cấu hình ASSISTANT_POSTGRES_URL.")
        if not os.environ.get("ASSISTANT_AUTH_SECRET"):
            raise RuntimeError("Production phải cấu hình ASSISTANT_AUTH_SECRET.")
        if os.environ.get("ASSISTANT_DEMO_AUTH", "").lower() == "true":
            raise RuntimeError("Demo authentication không được bật ở production.")
        if len(os.environ["ASSISTANT_MCP_SECRET"]) < 32 or len(os.environ["ASSISTANT_AUTH_SECRET"]) < 32:
            raise RuntimeError("Production secrets cần tối thiểu 32 ký tự.")
    return True

def auth_secret():
    secret = os.environ.get("ASSISTANT_AUTH_SECRET")
    if secret:
        return secret.encode()
    if IS_PRODUCTION:
        validate_settings()
    from src.assistant.security.secrets import MCP_SECRET
    return MCP_SECRET


validate_settings()
