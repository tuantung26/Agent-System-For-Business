from pydantic import BaseModel, ConfigDict, Field

from src.assistant.agents.supervisor.schemas import AgentName


class RoutingResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    agents: list[AgentName] = Field(min_length=1, max_length=6)
