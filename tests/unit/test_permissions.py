import unittest

from src.assistant.agents.hr.agent import agent as hr
from src.assistant.agents.data.agent import agent as data
from src.assistant.security.rbac import USERS
from src.assistant.tools.filters import select_tool


class ToolFilterTest(unittest.TestCase):
    def test_rejects_a_tool_outside_agents_allowlist(self):
        with self.assertRaises(PermissionError):
            select_tool(hr, USERS["mai"], "send_email")

    def test_read_report_requires_permission(self):
        with self.assertRaises(PermissionError):
            select_tool(data, USERS["an"], "get_report")
