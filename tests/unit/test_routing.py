import unittest

from src.assistant.agents.supervisor.agent import choose_agents


class RoutingTest(unittest.TestCase):
    def test_combined_question(self):
        self.assertEqual(choose_agents("Tôi còn bao nhiêu ngày phép? VPN bị lỗi."), ["hr", "it"])

    def test_email_body_does_not_route_other_agents(self):
        self.assertEqual(choose_agents("Gửi email: Báo cáo VPN đã xong"), ["email"])
