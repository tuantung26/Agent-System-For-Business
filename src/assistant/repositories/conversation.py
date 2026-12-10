from uuid import uuid4

from src.assistant.db.session import connect


def create(user):
    thread_id = str(uuid4())
    with connect() as connection:
        connection.execute(
            "INSERT INTO conversations VALUES (?, ?, ?, ?)",
            (thread_id, user.tenant, user.id, "Hội thoại mới"),
        )
    return {"id": thread_id, "title": "Hội thoại mới"}


def list_for(user):
    with connect() as connection:
        rows = connection.execute(
            "SELECT id, title FROM conversations WHERE tenant = ? AND owner = ? ORDER BY rowid DESC",
            (user.tenant, user.id),
        )
        return [dict(row) for row in rows]


def find(thread_id):
    with connect() as connection:
        return connection.execute("SELECT * FROM conversations WHERE id = ?", (thread_id,)).fetchone()


def name_if_new(thread_id, title):
    with connect() as connection:
        connection.execute(
            "UPDATE conversations SET title = ? WHERE id = ? AND title = 'Hội thoại mới'",
            (title[:75], thread_id),
        )
