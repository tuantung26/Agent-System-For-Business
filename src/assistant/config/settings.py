import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DB_PATH = Path(os.environ.get("ASSISTANT_DB_PATH", ROOT / ".demo/assistant.sqlite3")).resolve()
MODEL_CACHE = Path(os.environ.get("ASSISTANT_MODEL_CACHE", ROOT / ".demo/models")).resolve()
WEB_ORIGIN = os.environ.get("ASSISTANT_WEB_ORIGIN", "http://localhost:3000")
MAX_AGENT_STEPS = 6
