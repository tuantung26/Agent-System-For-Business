from uuid import uuid4

from src.assistant.rag.chunking import split_text
from src.assistant.rag.vector_store import index_chunks


def ingest(user, title, text, visibility="private", document_id=None):
    document_id = document_id or str(uuid4())
    index_chunks(document_id, user, title, visibility, split_text(text))
    return {"id": document_id, "title": title, "visibility": visibility}
