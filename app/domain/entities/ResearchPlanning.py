from pydantic import BaseModel


class ResearchPlan(BaseModel):
    execution_steps: list[str]
