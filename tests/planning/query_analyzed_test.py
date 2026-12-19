from app.application.services.planning.query_analyzer_service import QueryAnalyzerService
from app.application.services.generation.prompt_builder import PromptBuilder
from app.infrastruture.llm.llm_service import GeminiLLMService
from app.domain.entities.query_analyzer import QueryAnalyzer
from pydantic import ValidationError
import pytest


def test_analyze_query():
    prompt_builder = PromptBuilder()
    llm_service = GeminiLLMService()
    query_analyzer_service = QueryAnalyzerService(prompt_builder, llm_service)

    query = "How does Transformer attention work mathematically?"

    result = query_analyzer_service.analyze(query)

    print(result.model_dump_json(indent=4))  # Print the result in a readable format

    assert result is not None
    assert result.original_query == query
    assert result.research_type != ""
    assert result.complexity in ["low", "medium", "high"]
    assert isinstance(result.subtopics, list)
    assert isinstance(result.research_requirements, list)


def test_invalid_query_analysis():
    invalid_response = '{"original_query": "test", "complexity": 123}'

    with pytest.raises(ValidationError):
        QueryAnalyzer.model_validate_json(invalid_response)
