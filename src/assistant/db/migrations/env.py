from .versions import v001_initial, v002_document_department

MIGRATIONS = [(1, v001_initial.upgrade), (2, v002_document_department.upgrade)]


def migrate(connection):
    connection.execute("BEGIN IMMEDIATE")
    current = connection.execute("PRAGMA user_version").fetchone()[0]
    for version, apply in MIGRATIONS:
        if version > current:
            apply(connection)
            connection.execute(f"PRAGMA user_version = {version}")
