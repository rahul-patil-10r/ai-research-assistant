from app.domain.entities.ResearchPlanning import ResearchPlan
from app.application.services.prompt_builder import PromptBuilder
from app.infrastruture.llm.llm_service import GeminiLLMService


class ResearchPlanner:

    def __init__(self, prompt_builder: PromptBuilder, llm_service: GeminiLLMService):
        self.llm_service = llm_service
        self.prompt_builder = prompt_builder

    def plan_research(self, analyzed_query: str) -> ResearchPlan:
        prompt = self.prompt_builder.build_research_plan_prompt(analyzed_query)

        response = self.llm_service.generate(prompt)

        research_plan = ResearchPlan.model_validate_json(response)

        return research_plan
