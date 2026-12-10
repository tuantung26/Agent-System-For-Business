def upgrade(connection):
    connection.execute("ALTER TABLE documents ADD COLUMN department TEXT NOT NULL DEFAULT ''")
