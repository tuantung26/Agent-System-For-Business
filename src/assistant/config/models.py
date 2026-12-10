import os

from .yaml_files import read_config


def model_settings():
    defaults = read_config("models.yaml")
    return {
        "url": os.environ.get("ASSISTANT_LLM_URL", ""),
        "name": os.environ.get("ASSISTANT_LLM_MODEL", defaults["model"]),
        "timeout": defaults["timeout_seconds"],
    }
