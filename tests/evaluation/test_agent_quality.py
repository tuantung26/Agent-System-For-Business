import unittest

from src.assistant.observability.evaluation import evaluate_routing


class AgentQualityTest(unittest.TestCase):
    def test_demo_routing_dataset(self):
        _, failures = evaluate_routing()
        self.assertEqual(failures, [])
