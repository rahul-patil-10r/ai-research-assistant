from pydantic import BaseModel


class QueryAnalyzer(BaseModel):
    original_query: str
    research_type: str
    complexity: str
    subtopics: list[str]
    research_requirements: list[str]
