from app.application.services.research.research_service import ResearchService
from app.domain.entities.research_query import ResearchQuery
from app.domain.entities.research_result import ResearchResult
from app.domain.entities.source import Source
from app.application.use_cases.process_research_query import ProcessResearchQuery
from app.application.services.research.research_service import DefaultResearchService
from app.application.orchestrators.research_orchestrator import DefaultResearchOrchestrator
from app.application.services.research.source_retriever import FakeSourceRetriever
from app.application.services.generation.answer_generator import AnswerGenerator
from app.infrastruture.retrieval.tavily_retrival_service import TavilySourceRetriever
from app.infrastruture.llm.llm_service import OllamaLLMService
from app.infrastruture.llm.llm_service import OnlineLlmService




def test_process_research_query():

    query = ResearchQuery(
        question="What is vector database?",
        depth="deep",
        research_type="technical"
    )

    llm_service=OnlineLlmService()
    
    source_retriever = TavilySourceRetriever()

    answer_generator = AnswerGenerator(llm_service)
    
    research_service = DefaultResearchService(source_retriever,answer_generator)

    research_orchestration=DefaultResearchOrchestrator(research_service)

    use_case = ProcessResearchQuery(research_orchestration)

    result = use_case.execute(query)
    

    print("ANSWER IS : \n\n",result.answer)
    print("\n")
    print("SOURCES ARE : \n\n",result.sources)
    
    assert isinstance(result, ResearchResult)
    assert len(result.answer) > 0
    assert len(result.sources) > 0