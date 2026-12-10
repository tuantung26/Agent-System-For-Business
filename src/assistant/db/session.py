import sqlite3
from contextlib import contextmanager

from src.assistant.config.settings import DB_PATH

from .migrations.env import migrate


@contextmanager
def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def initialize_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with connect() as connection:
        migrate(connection)
