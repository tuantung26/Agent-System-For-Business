from src.assistant.agents.rag.agent import agent
from .specialist import specialist

node = specialist("rag", agent)
