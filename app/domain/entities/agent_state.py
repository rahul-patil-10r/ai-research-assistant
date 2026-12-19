from typing import Any

from pydantic import BaseModel, Field

from app.domain.entities.ResearchPlanning import ResearchPlan
from app.domain.entities.tool_selection import ToolSelection


class AgentState(BaseModel):
    """Tracks state across the steps of an agentic research run."""

    original_query: str
    research_plan: ResearchPlan | None = None
    tool_selection: ToolSelection | None = None
    tool_results: list[dict[str, Any]] = Field(default_factory=list)
    iteration: int = 0
    is_completed: bool = False
