from abc import ABC, abstractmethod


class ResearchTool(ABC):
    @abstractmethod
    def execute(self, query: str) -> dict:
        pass
