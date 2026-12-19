from app.application.services.generation.llm_service import LLMService
from app.application.services.generation.prompt_builder import PromptBuilder
from app.domain.entities.ResearchPlanning import ResearchPlan
from app.domain.entities.tool_selection import ToolSelection
from app.shared.json_utils import extract_json


class ToolSelectionService:
    """Selects appropriate research tools for each step in a ResearchPlan."""

    def __init__(
        self, prompt_builder: PromptBuilder, llm_service: LLMService
    ) -> None:
        self.llm_service = llm_service
        self.prompt_builder = prompt_builder

    def select_tools(self, research_plan: ResearchPlan) -> ToolSelection:
        """Return structured tool calls parsed from the LLM response."""
        research_plan_json = research_plan.model_dump_json()
        prompt = self.prompt_builder.build_tool_selection_prompt(research_plan_json)
        response = self.llm_service.generate(prompt)
        return ToolSelection.model_validate_json(extract_json(response))
