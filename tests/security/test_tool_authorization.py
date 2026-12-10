import asyncio
import unittest

from mcp_servers.shared.auth import sign_actor
from src.assistant.mcp_client.manager import session_for
from src.assistant.security.rbac import USERS
from tests.conftest import api_client, ask, login, new_thread


class AuthorizationTest(unittest.TestCase):
    def test_threads_do_not_leak_and_staff_cannot_view_audit(self):
        with api_client() as client:
            own = login(client, "mai")
            thread = new_thread(client, own)
            for other in ("an", "linh"):
                headers = login(client, other)
                self.assertEqual(client.get(f"/api/v1/conversations/{thread}", headers=headers).status_code, 404)
                self.assertEqual(client.get("/api/v1/admin/audit", headers=headers).status_code, 403)
            staff = login(client, "an")
            denied = ask(client, staff, new_thread(client, staff), "Xem báo cáo")
            self.assertIn("thiếu quyền", denied[-1][1]["text"])

    def test_mcp_write_rejects_a_valid_read_signature(self):
        async def attempt():
            async with session_for("email") as session:
                result = await session.call_tool("send_email", {
                    "actor": sign_actor(USERS["mai"]), "action_id": "never-created", "body": "demo",
                })
                self.assertTrue(result.isError)

        asyncio.run(attempt())
