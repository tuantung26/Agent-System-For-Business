from src.assistant.db.session import connect


def save_summary(thread_id, summary):
    with connect() as connection:
        connection.execute(
            """INSERT INTO summaries VALUES (?, ?)
               ON CONFLICT(thread_id) DO UPDATE SET text = excluded.text""",
            (thread_id, summary),
        )


def get_summary(thread_id):
    with connect() as connection:
        row = connection.execute("SELECT text FROM summaries WHERE thread_id = ?", (thread_id,)).fetchone()
        return row["text"] if row else ""
