import unittest

from tests.conftest import api_client, ask, decide, login, new_thread


class ChatFlowTest(unittest.TestCase):
    def test_upload_citation_approval_replay_and_audit(self):
        with api_client() as client:
            headers = login(client)
            thread = new_thread(client, headers)
            upload = client.post("/api/v1/documents", headers=headers, json={
                "title": "Cẩm nang Apricot", "text": "Apricot áp dụng quy trình bốn bước.",
            })
            self.assertEqual(upload.status_code, 201)

            events = ask(client, headers, thread, "Tra tài liệu: apricot")
            self.assertIn("[Cẩm nang Apricot, đoạn 1]", events[-1][1]["text"])

            event, pending = ask(client, headers, thread, "Gửi email: Tôi đã đọc tài liệu")[-1]
            self.assertEqual(event, "approval")
            self.assertEqual(pending["arguments"]["body"], "Tôi đã đọc tài liệu")
            before = client.get("/api/v1/admin/audit", headers=headers).json()
            self.assertNotIn("send_email", [row["tool"] for row in before])

            incomplete = ask(client, headers, thread, "Hỏi việc khác")
            self.assertEqual(incomplete[-1][0], "error")
            after = decide(client, headers, thread, pending, True)
            self.assertIn("Đã ghi nhận gửi email demo", after[-1][1]["text"])
            self.assertEqual(decide(client, headers, thread, pending, True)[-1][0], "error")
            audit = client.get("/api/v1/admin/audit", headers=headers).json()
            self.assertEqual([row["status"] for row in audit if row["tool"] == "send_email"], ["ok"])

    def test_deny_calendar_write_leaves_calendar_empty(self):
        with api_client() as client:
            headers = login(client, "an")
            thread = new_thread(client, headers)
            event, pending = ask(client, headers, thread, "Tạo lịch: Họp nhóm")[-1]
            self.assertEqual(event, "approval")
            self.assertIn("từ chối", decide(client, headers, thread, pending, False)[-1][1]["text"])
            self.assertIn("đang trống", ask(client, headers, thread, "Xem lịch")[-1][1]["text"])

    def test_ticket_approval_and_data_report(self):
        with api_client() as client:
            headers = login(client)
            thread = new_thread(client, headers)
            self.assertIn("Kiểm tra kết nối", ask(client, headers, thread, "VPN lỗi")[-1][1]["text"])
            event, pending = ask(client, headers, thread, "Tạo ticket: VPN lỗi")[-1]
            self.assertEqual(event, "approval")
            self.assertIn("Đã tạo ticket demo", decide(client, headers, thread, pending, True)[-1][1]["text"])
            self.assertIn("đang mở", ask(client, headers, thread, f"Xem ticket {pending['id']}")[-1][1]["text"])
            report = ask(client, headers, thread, "Xem báo cáo hoạt động")[-1][1]["text"]
            self.assertIn("1 hành động demo", report)
