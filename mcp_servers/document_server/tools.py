from mcp_servers.shared.auth import authorize
from src.assistant.rag.retriever import retrieve
from .config import PERMISSION
from .storage import list_documents as visible_documents, read_document


def register_tools(mcp):
    @mcp.tool()
    def search_documents(actor: str, query: str) -> dict:
        """Search chunks that the signed caller is allowed to read."""
        return {"matches": retrieve(authorize(actor, PERMISSION), query)}

    @mcp.tool()
    def list_documents(actor: str) -> dict:
        """List documents visible to the caller."""
        return {"documents": visible_documents(authorize(actor, PERMISSION))}

    @mcp.tool()
    def get_document(actor: str, document_id: str) -> dict:
        """Read a visible document by ID."""
        return {"chunks": read_document(authorize(actor, PERMISSION), document_id)}
