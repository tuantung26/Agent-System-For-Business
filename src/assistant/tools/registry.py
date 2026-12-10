from dataclasses import dataclass

from src.assistant.config.yaml_files import read_config


@dataclass(frozen=True)
class Tool:
    server: str
    permission: str
    approval: str = ""


TOOLS = {name: Tool(**entry) for name, entry in read_config("tools.yaml").items()}
