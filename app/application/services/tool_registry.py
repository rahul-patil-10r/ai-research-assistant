from app.domain.entities.services.interfaces.research_tool import ResearchTool


class ToolRegistry:
    def __init__(self):
        self.tools: dict[str, ResearchTool] = {}

    def register_tool(self, name: str, tool: ResearchTool):
        if name in self.tools:
            raise ValueError(f"Tool '{name}' is already registered")
        self.tools[name] = tool

    def get_tool(self, name: str) -> ResearchTool:
        if name not in self.tools:
            raise KeyError(f"Tool '{name}' not found")

        return self.tools[name]
