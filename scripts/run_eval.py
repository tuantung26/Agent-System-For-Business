import json

from src.assistant.observability.evaluation import evaluate_routing


def main():
    total, failures = evaluate_routing()
    print(json.dumps({"passed": total - len(failures), "total": total, "failures": failures}, ensure_ascii=False))
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
