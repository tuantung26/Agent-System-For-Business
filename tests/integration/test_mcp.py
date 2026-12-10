import asyncio
import unittest

from src.assistant.tools.loader import check_registry


class MCPDiscoveryTest(unittest.TestCase):
    def test_registry_matches_all_six_mcp_servers(self):
        asyncio.run(check_registry())
