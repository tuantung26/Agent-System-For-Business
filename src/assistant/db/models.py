SCHEMA = """
CREATE TABLE IF NOT EXISTS conversations (
    id TEXT PRIMARY KEY, tenant TEXT, owner TEXT, title TEXT
);
CREATE TABLE IF NOT EXISTS documents (
    id TEXT PRIMARY KEY, tenant TEXT, owner TEXT, title TEXT, visibility TEXT
);
CREATE TABLE IF NOT EXISTS chunks (
    document_id TEXT, position INTEGER, text TEXT, vector TEXT,
    PRIMARY KEY (document_id, position)
);
CREATE TABLE IF NOT EXISTS audit (
    id INTEGER PRIMARY KEY, tenant TEXT, actor TEXT, tool TEXT, status TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS demo_actions (
    id TEXT PRIMARY KEY, tenant TEXT, actor TEXT, tool TEXT, payload TEXT
);
CREATE TABLE IF NOT EXISTS summaries (
    thread_id TEXT PRIMARY KEY, text TEXT
);
"""
