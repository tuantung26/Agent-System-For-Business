import json

from src.assistant.agents.supervisor.agent import choose_agents
from src.assistant.config.settings import ROOT

DATASET = ROOT / "tests/evaluation/datasets/requests.json"


def routing_cases():
    return json.loads(DATASET.read_text(encoding="utf-8"))


def evaluate_routing():
    cases = routing_cases()
    failures = []
    for case in cases:
        actual = choose_agents(case["message"])
        if actual != case["agents"]:
            failures.append({**case, "actual": actual})
    return len(cases), failures
