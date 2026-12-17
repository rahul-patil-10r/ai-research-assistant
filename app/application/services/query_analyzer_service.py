from app.application.services.prompt_builder import PromptBuilder
from app.infrastruture.llm.llm_service import GeminiLLMService
from app.domain.entities.query_analyzer import QueryAnalyzer


class QueryAnalyzerService:

    def __init__(self, promptbuilder: PromptBuilder, llmservice: GeminiLLMService):
        self.llm_service = llmservice
        self.promptbuilder = promptbuilder

    def analyze(self, query: str) -> QueryAnalyzer:
        prompt = self.promptbuilder.build_query_analysis_prompt(query)

        answer = self.llm_service.generate(prompt)

        analyzed_result = QueryAnalyzer.model_validate_json(answer)

        return analyzed_result
