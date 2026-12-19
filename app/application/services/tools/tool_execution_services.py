from typing import Any

from app.domain.entities.tool_selection import ToolSelection
from app.application.services.tools.tool_registry import ToolRegistry


class ToolExecutionService:

    def __init__(self, tool_registry: ToolRegistry):
        self.tool_registry = tool_registry

    def execute_tools(self, tool_selection: ToolSelection) -> list[dict[str, Any]]:

        results = []

        for tool_call in tool_selection.tool_calls:

            tool = self.tool_registry.get_tool(tool_call.tool_name)

            result = tool.execute(tool_call.query)

            results.append(
                {
                    "tool_name": tool_call.tool_name,
                    "query": tool_call.query,
                    "result": result,
                }
            )

        return results
