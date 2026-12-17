import requests
import feedparser


class PaperSearchService:
    def __init__(self):
        self.url = "http://export.arxiv.org/api/query"

    def search_papers(self, search_query: str, max_results: int = 10) -> list[dict]:
        params = {
            "search_query": f"all:{search_query}",
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }

        response = requests.get(self.url, params=params, timeout=30)
        response.raise_for_status()

        feed = feedparser.parse(response.text)
        papers = []
        for paper in feed.entries:
            papers.append(
                {
                    "title": paper.title,
                    "summary": paper.summary,
                    "authors": [author.name for author in paper.authors],
                    "published": paper.published,
                    "updated": paper.updated,
                    "paper_url": paper.link,
                    "pdf_url": next(
                        (
                            link.href
                            for link in paper.links
                            if link.type == "application/pdf"
                        ),
                        None,
                    ),
                    "categories": [tag.term for tag in paper.tags],
                }
            )

        return papers
