from app.application.services.planning.research_planner import ResearchPlanner
from app.application.services.planning.query_analyzer_service import QueryAnalyzerService
from app.application.services.generation.prompt_builder import PromptBuilder
from app.infrastruture.llm.llm_service import GeminiLLMService


def test_research_planned():
    query = "what is Rag and how does it work in morden days?"
    analyzer = QueryAnalyzerService(PromptBuilder(), GeminiLLMService())
    response = analyzer.analyze(query)
    planner = ResearchPlanner(PromptBuilder(), GeminiLLMService())
    research_plan = planner.plan_research(response)
    i = 0
    for plan in research_plan.execution_steps:

        print(f"{i} : ", plan)
        i += 1

    assert research_plan is not None
    assert research_plan.execution_steps is not None
    assert isinstance(research_plan.execution_steps, list)
    assert len(research_plan.execution_steps) > 0
