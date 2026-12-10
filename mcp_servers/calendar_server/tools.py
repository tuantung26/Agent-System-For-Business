from mcp_servers.shared.auth import action_scope, authorize
from .client import events_for, record_event
from .config import PERMISSION
from .schemas import EventDemo


def register_tools(mcp):
    @mcp.tool()
    def list_events(actor: str) -> dict:
        """List the caller's simulated calendar events."""
        return {"events": events_for(authorize(actor, PERMISSION))}

    @mcp.tool()
    def create_event(actor: str, action_id: str, title: str) -> EventDemo:
        """Record a simulated calendar event."""
        scope = action_scope("create_event", action_id, {"action_id": action_id, "title": title})
        user = authorize(actor, PERMISSION, scope)
        return record_event(user, action_id, title)
