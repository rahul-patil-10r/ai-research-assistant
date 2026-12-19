from app.application.services.generation.llm_service import LLMService
from app.application.services.generation.prompt_builder import PromptBuilder
from app.domain.entities.ResearchPlanning import ResearchPlan
from app.shared.json_utils import extract_json


class ResearchPlanner:
    """Generates a step-by-step ResearchPlan from an analyzed query."""

    def __init__(self, prompt_builder: PromptBuilder, llm_service: LLMService) -> None:
        self.llm_service = llm_service
        self.prompt_builder = prompt_builder

    def plan_research(self, analyzed_query: str) -> ResearchPlan:
        """Return a structured research plan parsed from the LLM response."""
        prompt = self.prompt_builder.build_research_plan_prompt(analyzed_query)
        response = self.llm_service.generate(prompt)
        return ResearchPlan.model_validate_json(extract_json(response))
