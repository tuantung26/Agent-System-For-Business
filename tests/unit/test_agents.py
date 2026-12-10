import unittest

from src.assistant.agents.email.agent import agent as email
from src.assistant.agents.hr.agent import agent as hr


class AgentTest(unittest.TestCase):
    def test_hr_plans_two_tool_calls(self):
        calls = hr.plan("Tôi còn bao nhiêu ngày phép và chính sách nghỉ phép thế nào?")
        self.assertEqual([call["name"] for call in calls], ["get_leave_balance", "get_leave_policy"])

    def test_email_body_cannot_change_requested_operation(self):
        call = email.plan("Soạn email: Nhắc cả nhóm tạo lịch")[0]
        self.assertEqual(call["name"], "draft_email")
        self.assertIn("tạo lịch", call["arguments"]["body"])
