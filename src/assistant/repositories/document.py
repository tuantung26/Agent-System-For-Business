from src.assistant.db.session import connect
from src.assistant.security.rbac import User

DOCUMENT_ACCESS = """d.tenant = ? AND (
    d.owner = ? OR d.visibility = 'tenant' OR (d.visibility = 'department' AND d.department = ?)
)"""


def save_document(document_id, owner, title, visibility, chunks):
    with connect() as connection:
        inserted = connection.execute(
            """INSERT OR IGNORE INTO documents (id, tenant, owner, title, visibility, department)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (document_id, owner.tenant, owner.id, title, visibility, owner.department),
        )
        if inserted.rowcount:
            connection.executemany(
                "INSERT INTO chunks (document_id, position, text) VALUES (?, ?, ?)",
                [(document_id, index, text) for index, text in enumerate(chunks, start=1)],
            )


def list_documents(user: User):
    with connect() as connection:
        rows = connection.execute(
            f"""SELECT d.id, d.title, d.visibility FROM documents d
                WHERE {DOCUMENT_ACCESS} ORDER BY d.title, d.id""",
            (user.tenant, user.id, user.department),
        )
        return [dict(row) for row in rows]


def _read_chunks(scope="", parameters=()):
    with connect() as connection:
        rows = connection.execute(
            f"""SELECT d.id, d.title, c.position, c.text FROM chunks c
               JOIN documents d ON d.id = c.document_id
               {scope}
               ORDER BY d.id, c.position""",
            parameters,
        )
        return [dict(row) for row in rows]


def visible_chunks(user: User):
    return _read_chunks(f"WHERE {DOCUMENT_ACCESS}", (user.tenant, user.id, user.department))


def all_chunks():
    return _read_chunks()
