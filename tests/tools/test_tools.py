from app.infrastruture.tools.paper_search_tool import PaperSearchTool
from app.infrastruture.tools.retriever_tool import RetrieverTool
from app.infrastruture.tools.web_search_tool import WebSearchTool

print("Running test_tools.py...")  # Print a message indicating the start of the test


def test_paper_search_tool_execute():
    tool = PaperSearchTool()
    query = "machine learning"
    max_results = 5
    results = tool.execute(query, max_results)

    print(f"Results: {results}")  # Print the results for debugging

    assert isinstance(results, dict)
    assert "results" in results
    assert isinstance(results["results"], list)
    assert len(results["results"]) <= max_results
    for result in results["results"]:
        assert isinstance(result, dict)
        assert "title" in result
        assert "authors" in result
        assert "summary" in result
        assert "paper_url" in result


def test_web_search_tool_execute():
    tool = WebSearchTool()
    query = "artificial intelligence"
    results = tool.execute(query)

    print(f"Results: {results}")  # Print the results for debugging

    assert isinstance(results, dict)
    assert "results" in results
    assert isinstance(results["results"], list)


def test_retriever_tool_execute():
    tool = RetrieverTool()
    query = "what is rag"
    results = tool.execute(query)

    print(f"Results: {results}")  # Print the results for debugging

    assert isinstance(results, dict)
    assert "results" in results
    assert isinstance(results["results"], list)
