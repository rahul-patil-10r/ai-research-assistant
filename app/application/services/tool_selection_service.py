from app.domain.entities.ResearchPlanning import ResearchPlan
from app.domain.entities.tool_selection import ToolSelection
from app.application.services.prompt_builder import PromptBuilder
from app.infrastruture.llm.llm_service import GeminiLLMService


class ToolSelectionService:
    def __init__(
        self, prompt_builder: PromptBuilder, llm_service: GeminiLLMService
    ) -> str:
        self.llm_service = llm_service
        self.prompt_builder = prompt_builder

    def select_tools(self, research_plan: ResearchPlan) -> ToolSelection:
        research_plan_json = research_plan.model_dump_json()

        prompt = self.prompt_builder.build_tool_selection_prompt(research_plan_json)

        response = self.llm_service.generate(prompt)

        tool_selection = ToolSelection.model_validate_json(response)

        return tool_selection
