import asyncio

from src.assistant.tools.loader import check_registry
from .seed_db import main as seed


def main():
    seed()
    asyncio.run(check_registry())
    print("MCP registry matches all six servers.")


if __name__ == "__main__":
    main()
