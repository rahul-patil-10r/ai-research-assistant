from app.domain.entities.services.interfaces.research_tool import ResearchTool
from app.infrastruture.retrieval.tavily_retrival_service import TavilyRetrievalService


class WebSearchTool(ResearchTool):
    def __init__(self):
        self.retriever = TavilyRetrievalService()

    def execute(self, query) -> dict:
        return self.retriever.retrieve(query)
