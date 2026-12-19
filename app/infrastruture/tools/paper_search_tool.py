from app.domain.entities.services.interfaces.research_tool import ResearchTool
from app.infrastruture.services.paper_search_service import PaperSearchService


class PaperSearchTool(ResearchTool):
    """Tool wrapper around PaperSearchService returning structured arXiv results."""

    def __init__(self, paper_search_service: PaperSearchService | None = None) -> None:
        self.paper_search_service = paper_search_service or PaperSearchService()

    def execute(self, query: str, max_results: int = 10) -> dict:
        """Search arXiv papers for the given query string."""
        papers = self.paper_search_service.search_papers(query, max_results)
        return {"results": papers}
