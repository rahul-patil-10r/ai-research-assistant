import pytest
from pydantic import ValidationError
from unittest.mock import Mock

from app.application.services.generation.llm_service import LLMService
from app.application.services.generation.prompt_builder import PromptBuilder
from app.application.services.planning.query_analyzer_service import (
    QueryAnalyzerService,
)
from app.application.services.planning.research_planner import ResearchPlanner
from app.application.services.tools.tool_selection_service import ToolSelectionService
from app.domain.entities.ResearchPlanning import ResearchPlan
from app.domain.entities.message import Message, MessageRole
from app.infrastruture.tools.paper_search_tool import PaperSearchTool
from app.shared.json_utils import extract_json


class FakeLLMService(LLMService):
    """Deterministic fake LLM for offline unit testing."""

    def __init__(self, response: str) -> None:
        self.response = response

    def generate(self, prompt: str) -> str:
        return self.response


def test_message_role_values_are_strings():
    assert MessageRole.USER.value == "user"
    assert MessageRole.ASSISTANT.value == "assistant"
    assert MessageRole.SYSTEM.value == "system"
    msg = Message(role=MessageRole.ASSISTANT, content="hello")
    assert msg.role == "assistant"


def test_extract_json_strips_code_fences():
    fenced = '```json\n{"execution_steps": ["Step 1"]}\n```'
    assert extract_json(fenced) == '{"execution_steps": ["Step 1"]}'
    assert extract_json('  {"a": 1}  ') == '{"a": 1}'


def test_query_analyzer_handles_fenced_json():
    raw = """```json
    {
        "original_query": "What is RAG?",
        "research_type": "explanatory",
        "complexity": "low",
        "subtopics": ["retrieval"],
        "research_requirements": ["definitions"]
    }
    ```"""
    service = QueryAnalyzerService(PromptBuilder(), FakeLLMService(raw))
    result = service.analyze("What is RAG?")
    assert result.original_query == "What is RAG?"
    assert result.complexity == "low"


def test_research_planner_handles_fenced_json():
    raw = '```json\n{"execution_steps": ["Search web", "Synthesize"]}\n```'
    planner = ResearchPlanner(PromptBuilder(), FakeLLMService(raw))
    plan = planner.plan_research("query analysis json")
    assert plan.execution_steps == ["Search web", "Synthesize"]


def test_tool_selection_handles_fenced_json():
    raw = """```json
    {
        "tool_calls": [
            {"tool_name": "paper_search", "query": "RAG survey"}
        ]
    }
    ```"""
    service = ToolSelectionService(PromptBuilder(), FakeLLMService(raw))
    selection = service.select_tools(ResearchPlan(execution_steps=["Find papers"]))
    assert len(selection.tool_calls) == 1
    assert selection.tool_calls[0].tool_name == "paper_search"


def test_invalid_json_raises_validation_error():
    service = ResearchPlanner(PromptBuilder(), FakeLLMService("not valid json"))
    with pytest.raises(ValidationError):
        service.plan_research("query analysis json")


def test_paper_search_tool_returns_results_dict():
    mock_service = Mock()
    mock_service.search_papers.return_value = [{"title": "Paper A"}]
    tool = PaperSearchTool(paper_search_service=mock_service)

    result = tool.execute("RAG", max_results=3)

    assert result == {"results": [{"title": "Paper A"}]}
    mock_service.search_papers.assert_called_once_with("RAG", 3)
