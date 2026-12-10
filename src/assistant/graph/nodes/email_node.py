from src.assistant.agents.email.agent import agent
from .specialist import specialist

node = specialist("email", agent)
