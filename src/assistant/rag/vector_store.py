from contextlib import closing, contextmanager
from uuid import NAMESPACE_URL, uuid5

from portalocker import Lock
from qdrant_client import QdrantClient, models

from src.assistant.db import session as database
from src.assistant.repositories.document import all_chunks, save_document, visible_chunks

from .embeddings import VECTOR_SIZE, encode

COLLECTION = "multilingual_e5_small_chunks"


@contextmanager
def open_index():
    path = database.DB_PATH.with_suffix(".qdrant")
    path.parent.mkdir(parents=True, exist_ok=True)
    # API, worker and the MCP subprocess share the index. Local Qdrant permits one open client.
    with Lock(f"{path}.lock", timeout=15):
        with closing(QdrantClient(path=str(path))) as index:
            if not index.collection_exists(COLLECTION):
                index.create_collection(
                    COLLECTION, vectors_config=models.VectorParams(size=VECTOR_SIZE, distance=models.Distance.COSINE),
                )
            yield index


def chunks_by_id(rows):
    return {
        str(uuid5(NAMESPACE_URL, f"{row['id']}:{row['position']}:{row['text']}")): row
        for row in rows
    }


def store_missing_vectors(index, chunks):
    if not chunks:
        return
    stored = index.retrieve(COLLECTION, ids=list(chunks), with_payload=False, with_vectors=False)
    existing_ids = {point.id for point in stored}
    missing_ids = [point_id for point_id in chunks if point_id not in existing_ids]
    if missing_ids:
        vectors = encode([chunks[point_id]["text"] for point_id in missing_ids], "passage")
        index.upsert(
            COLLECTION,
            points=[models.PointStruct(id=point_id, vector=vector) for point_id, vector in zip(missing_ids, vectors, strict=True)],
        )


def index_chunks(document_id, user, title, visibility, chunks):
    rows = [{"id": document_id, "position": position, "text": text} for position, text in enumerate(chunks, start=1)]
    with open_index() as index:
        store_missing_vectors(index, chunks_by_id(rows))
        save_document(document_id, user, title, visibility, chunks)


def index_existing_documents():
    with open_index() as index:
        store_missing_vectors(index, chunks_by_id(all_chunks()))


def score_visible_chunks(user, query: str, limit: int = 2):
    # SQLite is authoritative for document permissions and passage text.
    chunks = chunks_by_id(visible_chunks(user))
    if not chunks:
        return []
    (vector,) = encode([query], "query")
    with open_index() as index:
        store_missing_vectors(index, chunks)
        result = index.query_points(
            COLLECTION,
            query=vector,
            query_filter=models.Filter(must=[models.HasIdCondition(has_id=list(chunks))]),
            limit=limit,
        )
    return [(point.score, chunks[point.id]) for point in result.points]
