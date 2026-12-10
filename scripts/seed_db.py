from src.assistant.db.session import initialize_db
from src.assistant.services.document import seed_documents


def main():
    initialize_db()
    seed_documents()
    print("Ready: demo documents for ACME and Orbit.")


if __name__ == "__main__":
    main()
