from src.assistant.rag.reranker import top_chunks
from src.assistant.rag.vector_store import score_visible_chunks


def retrieve(user, query: str):
    return top_chunks(score_visible_chunks(user, query))
