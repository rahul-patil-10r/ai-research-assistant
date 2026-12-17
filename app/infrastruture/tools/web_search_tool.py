from app.domain.entities.research_query import Depth, ResearchQuery, ResearchType
from app.domain.entities.services.interfaces.research_tool import ResearchTool
from app.infrastruture.retrieval.tavily_retrival_service import TavilySourceRetriever


class WebSearchTool(ResearchTool):
    """Tool wrapper around TavilySourceRetriever returning structured search results."""

    def __init__(self, retriever: TavilySourceRetriever | None = None):
        self.retriever = retriever or TavilySourceRetriever()

    def execute(self, query: str) -> dict:
        """Execute a web search for the given query string."""
        research_query = ResearchQuery(
            question=query,
            depth=Depth.STANDARD,
            research_type=ResearchType.GENERAL,
        )
        sources = self.retriever.retrieve(research_query)
        return {"results": [source.model_dump() for source in sources]}
