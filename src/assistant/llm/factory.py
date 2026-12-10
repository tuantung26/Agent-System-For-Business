from src.assistant.config.models import model_settings
from .providers import OpenAICompatible


def routing_model():
    settings = model_settings()
    if settings["url"]:
        return OpenAICompatible(settings["url"], settings["name"], settings["timeout"])
    return None
