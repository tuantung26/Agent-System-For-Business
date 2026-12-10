from src.assistant.repositories.document import list_documents, visible_chunks


def read_document(user, document_id):
    return [
        {"position": row["position"], "text": row["text"]}
        for row in visible_chunks(user) if row["id"] == document_id
    ]
