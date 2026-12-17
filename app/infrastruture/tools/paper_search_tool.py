from app.domain.entities.services.interfaces.research_tool import ResearchTool
from app.infrastruture.services.paper_search_service import PaperSearchService


class PaperSearchTool(ResearchTool):
    def __init__(self):
        self.paper_search_service = PaperSearchService()

    def execute(self, query: str, max_results: int = 10) -> list[dict]:
        return self.paper_search_service.search_papers(query, max_results)
