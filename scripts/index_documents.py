import argparse
import json

from src.assistant.security.rbac import USERS
from src.assistant.workers.tasks import TASKS


def main():
    parser = argparse.ArgumentParser(description="Index one demo .txt or .md document.")
    parser.add_argument("path")
    parser.add_argument("--user", choices=USERS, default="mai")
    parser.add_argument("--visibility", choices=["private", "department", "tenant"], default="private")
    args = parser.parse_args()
    result = TASKS["index_document"](USERS[args.user], args.path, args.visibility)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
