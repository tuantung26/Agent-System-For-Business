from mcp_servers.shared.auth import authorize
from .config import PERMISSION
from .connection import run_query
from .query_guard import QUERIES
from .schemas import Report


def register_tools(mcp):
    @mcp.tool()
    def get_schema(actor: str) -> dict:
        """List the available demo report keys."""
        authorize(actor, PERMISSION)
        return {"reports": list(QUERIES)}

    @mcp.tool()
    def execute_readonly_query(actor: str, report: str) -> Report:
        """Run a named, read-only report inside the caller's tenant."""
        user = authorize(actor, PERMISSION)
        return {"report": report, "total": run_query(report, user.tenant)}

    @mcp.tool()
    def get_report(actor: str) -> Report:
        """Count the demo actions in the caller's tenant."""
        user = authorize(actor, PERMISSION)
        return {"report": "activity", "total": run_query("activity", user.tenant)}
