from mcp_servers.shared.auth import action_scope, authorize
from .client import create_demo_ticket, ticket_status
from .config import PERMISSION
from .schemas import TicketStatus


def register_tools(mcp):
    @mcp.tool()
    def search_it_knowledge(actor: str) -> dict:
        """Get the tenant's IT support instructions."""
        authorize(actor, PERMISSION)
        return {"answer": "Kiểm tra kết nối mạng, mở ứng dụng VPN và đăng nhập lại. Nếu lỗi tiếp diễn, hãy tạo ticket IT."}

    @mcp.tool()
    def create_ticket(actor: str, action_id: str, description: str) -> dict:
        """Save a simulated IT ticket."""
        scope = action_scope("create_ticket", action_id, {"action_id": action_id, "description": description})
        user = authorize(actor, PERMISSION, scope)
        return create_demo_ticket(user, action_id, description)

    @mcp.tool()
    def get_ticket_status(actor: str, ticket_id: str) -> TicketStatus:
        """Read a simulated ticket belonging to the caller."""
        return ticket_status(authorize(actor, PERMISSION), ticket_id)
