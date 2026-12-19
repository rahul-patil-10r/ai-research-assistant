from app.domain.entities.agent_state import AgentState
from app.domain.entities.ResearchPlanning import ResearchPlan
from app.domain.entities.tool_selection import ToolCall, ToolSelection


def test_agent_state_creation():

    state = AgentState(original_query="Research AI agents")

    assert state.original_query == "Research AI agents"
    assert state.research_plan is None
    assert state.tool_selection is None
    assert state.tool_results == []
    assert state.iteration == 0
    assert state.is_completed is False


def test_agent_state_with_research_plan():

    plan = ResearchPlan(execution_steps=["Search papers", "Analyze results"])

    state = AgentState(original_query="Research RAG", research_plan=plan)

    assert state.research_plan == plan


def test_agent_state_with_tool_selection():

    selection = ToolSelection(
        tool_calls=[ToolCall(tool_name="web_search", query="Latest AI research")]
    )

    state = AgentState(original_query="Research AI", tool_selection=selection)

    assert len(state.tool_selection.tool_calls) == 1


def test_agent_state_independent_lists():

    state1 = AgentState(original_query="Query 1")
    state2 = AgentState(original_query="Query 2")

    state1.tool_results.append({"result": "Data"})

    assert state2.tool_results == []


def test_agent_state_update():

    state = AgentState(original_query="Research AI")

    state.iteration = 1
    state.is_completed = True

    assert state.iteration == 1
    assert state.is_completed is True
