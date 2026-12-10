from src.assistant.db.session import initialize_db
from src.assistant.rag.ingestion import ingest
from src.assistant.rag.loaders import load_text


def ingest_file(user, path, visibility):
    title, text = load_text(path)
    initialize_db()
    return ingest(user, title, text, visibility)
