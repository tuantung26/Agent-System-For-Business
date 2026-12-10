import unittest

from tests.conftest import api_client, ask, login, new_thread


class GraphTest(unittest.TestCase):
    def test_hr_runs_two_real_mcp_tool_calls_and_saves_history(self):
        with api_client() as client:
            headers = login(client)
            thread = new_thread(client, headers)
            events = ask(client, headers, thread, "Tôi còn bao nhiêu ngày phép và chính sách nghỉ phép?")
            stages = [data["node"] for event, data in events if event == "stage"]
            self.assertEqual(stages, ["context", "supervisor", "hr", "supervisor", "final"])
            answer = events[-1][1]["text"]
            self.assertIn("8 ngày phép", answer)
            self.assertIn("12 ngày phép/năm", answer)
            history = client.get(f"/api/v1/conversations/{thread}", headers=headers).json()
            self.assertEqual(history["messages"][-1]["text"], answer)
            self.assertIn("ngày phép", history["summary"])

    def test_general_has_local_tools_without_mcp(self):
        with api_client() as client:
            headers = login(client)
            events = ask(client, headers, new_thread(client, headers), "Bây giờ là mấy giờ?")
            self.assertIn("UTC", events[-1][1]["text"])
