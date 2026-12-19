from app.application.services.generation.llm_service import LLMService
from app.application.services.generation.prompt_builder import PromptBuilder
from app.domain.entities.query_analyzer import QueryAnalyzer
from app.shared.json_utils import extract_json


class QueryAnalyzerService:
    """Analyzes a user query into a structured QueryAnalyzer model."""

    def __init__(self, promptbuilder: PromptBuilder, llmservice: LLMService) -> None:
        self.llm_service = llmservice
        self.promptbuilder = promptbuilder

    def analyze(self, query: str) -> QueryAnalyzer:
        """Return structured query analysis parsed from the LLM response."""
        prompt = self.promptbuilder.build_query_analysis_prompt(query)
        answer = self.llm_service.generate(prompt)
        return QueryAnalyzer.model_validate_json(extract_json(answer))
