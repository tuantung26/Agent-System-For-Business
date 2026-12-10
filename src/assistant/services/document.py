from src.assistant.rag.ingestion import ingest
from src.assistant.rag.vector_store import index_existing_documents
from src.assistant.repositories.document import list_documents
from src.assistant.security.permissions import require_permission
from src.assistant.security.rbac import USERS


def create_document(user, title, text, visibility):
    require_permission(user, "documents")
    return ingest(user, title, text, visibility)


def documents_for(user):
    require_permission(user, "documents")
    return list_documents(user)


def seed_documents():
    ingest(
        USERS["mai"], "Cẩm nang làm việc từ xa",
        "Nhân viên ACME được làm việc từ xa tối đa hai ngày mỗi tuần. "
        "Hãy đăng ký ngày làm việc từ xa với quản lý trước một ngày.",
        visibility="tenant", document_id="acme-remote-work",
    )
    ingest(
        USERS["linh"], "Cẩm nang Orbit",
        "Nhân viên Orbit đăng ký làm việc từ xa qua cổng nội bộ Orbit.",
        visibility="tenant", document_id="orbit-remote-work",
    )
    index_existing_documents()
