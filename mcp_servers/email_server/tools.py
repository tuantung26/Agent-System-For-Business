from mcp_servers.shared.auth import action_scope, authorize
from .client import draft, record_send
from .config import PERMISSION
from .schemas import Draft, SentDemo


def register_tools(mcp):
    @mcp.tool()
    def search_emails(actor: str) -> dict:
        """Return a fixture from the demo mailbox."""
        user = authorize(actor, PERMISSION)
        return {"subject": f"Chào mừng {user.name} đến với hộp thư demo"}

    @mcp.tool()
    def draft_email(actor: str, body: str) -> Draft:
        """Build a draft to the fixed demo recipient."""
        authorize(actor, PERMISSION)
        return draft(body)

    @mcp.tool()
    def send_email(actor: str, action_id: str, body: str) -> SentDemo:
        """Record a simulated send to the fixed demo recipient."""
        scope = action_scope("send_email", action_id, {"action_id": action_id, "body": body})
        user = authorize(actor, PERMISSION, scope)
        return record_send(user, action_id, body)
