import pytest
from unittest.mock import Mock

from app.application.services.tools.tool_execution_services import ToolExecutionService
from app.application.services.tools.tool_registry import ToolRegistry
from app.domain.entities.tool_selection import ToolCall, ToolSelection


def test_execute_single_tool():
    registry = ToolRegistry()

    mock_tool = Mock()
    mock_tool.execute.return_value = {"answer": "Research result"}

    registry.register_tool("web_search", mock_tool)

    service = ToolExecutionService(registry)

    selection = ToolSelection(
        tool_calls=[ToolCall(tool_name="web_search", query="Latest AI research")]
    )

    results = service.execute_tools(selection)

    assert len(results) == 1
    assert results[0]["tool_name"] == "web_search"
    assert results[0]["query"] == "Latest AI research"
    assert results[0]["result"] == {"answer": "Research result"}

    mock_tool.execute.assert_called_once_with("Latest AI research")


def test_execute_multiple_tools():
    registry = ToolRegistry()

    web_tool = Mock()
    web_tool.execute.return_value = {"source": "Web"}

    paper_tool = Mock()
    paper_tool.execute.return_value = {"source": "Paper"}

    registry.register_tool("web_search", web_tool)
    registry.register_tool("paper_search", paper_tool)

    service = ToolExecutionService(registry)

    selection = ToolSelection(
        tool_calls=[
            ToolCall(tool_name="web_search", query="AI agents"),
            ToolCall(tool_name="paper_search", query="RAG systems"),
        ]
    )

    results = service.execute_tools(selection)

    assert len(results) == 2
    assert results[0]["result"] == {"source": "Web"}
    assert results[1]["result"] == {"source": "Paper"}

    web_tool.execute.assert_called_once_with("AI agents")
    paper_tool.execute.assert_called_once_with("RAG systems")


def test_unknown_tool_raises_error():
    registry = ToolRegistry()
    service = ToolExecutionService(registry)

    selection = ToolSelection(
        tool_calls=[ToolCall(tool_name="unknown_tool", query="Test query")]
    )

    with pytest.raises(KeyError):
        service.execute_tools(selection)


def test_empty_tool_selection():
    registry = ToolRegistry()
    service = ToolExecutionService(registry)

    selection = ToolSelection(tool_calls=[])

    results = service.execute_tools(selection)

    assert results == []
