from app.application.services.tools.tool_registry import ToolRegistry
from app.infrastruture.tools.web_search_tool import WebSearchTool


def test():
    name = "web search"
    tool = WebSearchTool()
    toolregistry = ToolRegistry()

    toolregistry.register_tool(name, tool)

    assert toolregistry.get_tool(name) == tool
