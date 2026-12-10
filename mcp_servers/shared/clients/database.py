import sqlite3
from contextlib import closing

from src.assistant.config.settings import DB_PATH


def readonly_connection():
    return closing(sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True))
