from mcp_servers.shared.auth import authorize
from .config import PERMISSION
from .schemas import LeaveBalance
from .services import LEAVE_DAYS, leave_policy


def register_tools(mcp):
    @mcp.tool()
    def get_leave_balance(actor: str) -> LeaveBalance:
        """Read the signed caller's leave balance."""
        user = authorize(actor, PERMISSION)
        return {"days": LEAVE_DAYS[user.id]}

    @mcp.tool()
    def get_leave_policy(actor: str) -> dict:
        """Read the caller's tenant leave policy."""
        return {"policy": leave_policy(authorize(actor, PERMISSION))}

    @mcp.tool()
    def get_employee_profile(actor: str) -> dict:
        """Read the signed caller's profile."""
        user = authorize(actor, PERMISSION)
        return {"name": user.name, "tenant": user.tenant, "role": user.role}
