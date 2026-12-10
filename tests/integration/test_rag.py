import unittest

from src.assistant.db.session import initialize_db
from src.assistant.rag.ingestion import ingest
from src.assistant.rag.retriever import retrieve
from src.assistant.repositories.document import save_document
from src.assistant.security.rbac import USERS, User
from src.assistant.services.document import seed_documents
from tests.conftest import isolated_db


class RagTest(unittest.TestCase):
    def test_semantic_retrieval_reindexes_existing_documents(self):
        with isolated_db():
            initialize_db()
            user = USERS["mai"]
            save_document("legacy", user, "Quy định làm từ xa", "private", [
                "Nhân viên được làm việc tại nhà hai ngày mỗi tuần.",
            ])
            save_document("printer", user, "Hướng dẫn máy in", "private", [
                "Nếu máy in bị kẹt giấy, vui lòng mở nắp và kiểm tra khay.",
            ])
            seed_documents()
            matches = retrieve(user, "How many days per week can I work from home?")
            self.assertEqual({row["id"] for row in matches}, {"legacy", "acme-remote-work"})
            orbit = retrieve(USERS["linh"], "Can I work from home?")
            self.assertEqual([row["id"] for row in orbit], ["orbit-remote-work"])

    def test_search_applies_owner_and_tenant_scope_before_ranking(self):
        with isolated_db():
            initialize_db()
            ingest(USERS["mai"], "Riêng", "quy trình apricot")
            ingest(USERS["mai"], "ACME", "quy trình apricot", visibility="tenant")
            ingest(USERS["linh"], "Orbit", "quy trình apricot", visibility="tenant")
            self.assertEqual({row["title"] for row in retrieve(USERS["mai"], "apricot")}, {"Riêng", "ACME"})
            self.assertEqual([row["title"] for row in retrieve(USERS["an"], "apricot")], ["ACME"])
            self.assertEqual([row["title"] for row in retrieve(USERS["linh"], "apricot")], ["Orbit"])

    def test_department_sharing_stays_inside_the_tenant(self):
        with isolated_db():
            initialize_db()
            ingest(USERS["mai"], "Nội bộ HR", "chính sách apricot", visibility="department")
            same_department = User("hoa", "acme", "staff", "Hoa", "HR")
            other_tenant = User("hoa", "orbit", "staff", "Hoa", "HR")
            self.assertEqual([row["title"] for row in retrieve(same_department, "apricot")], ["Nội bộ HR"])
            self.assertEqual(retrieve(USERS["an"], "apricot"), [])
            self.assertEqual(retrieve(other_tenant, "apricot"), [])
