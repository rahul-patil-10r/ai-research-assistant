from abc import ABC, abstractmethod
from app.application.services.generation.llm_service import LLMService


class AnswerGenerator():
    def __init__(self,llm_service:LLMService):
        self.llm_service=llm_service
        
    def generate(self,prompt:str) -> str:
        return self.llm_service.generate(prompt)
        
        
      
