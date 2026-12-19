from http import client

import ollama 
import os
import requests
from google import genai
from dotenv import load_dotenv
from app.application.services.generation.llm_service import LLMService

# from app.application.services.generation.answer_generator import AnswerGenerator
# from app.domain.entities.source import Source,SourceType
# from app.domain.entities.research_query import ResearchQuery


load_dotenv()


class OllamaLLMService(LLMService):
    def __init__(self,model:str="llama3:latest"):
        self.model=model
        
    def generate(self,prompt:str)->str:
        response=ollama.chat(
            model=self.model,
            messages=[
                    {
                        "role":"user",
                        "content":prompt
                    }
                ]
            )

        
        content = response["message"]["content"]
        if not isinstance(content,str) or not content.strip():
            raise ValueError("LLM response content is empty or not a string")
        
        return content
        
        

class OnlineLlmService(LLMService):
    def __init__(self, model: str = "deepseek-ai/DeepSeek-V4-Pro"):
        self.model = model

    def generate(self, prompt)->str:
        url = "https://router.huggingface.co/v1/chat/completions"
                
        headers = {
            "Authorization": f"Bearer {os.getenv('HFKey')}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
        
        response = requests.post(url, headers=headers, json=payload,timeout=60)
        
        response.raise_for_status()

        data = response.json()

        try:
            content=data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            raise ValueError("Invalid LLM response structure")

        if not isinstance(content,str) or not content.strip():
            raise ValueError("LLM response content is empty or not a string")
        
        return content


class GeminiLLMService(LLMService):
    def __init__(self, model: str = "gemini-3.5-flash-lite"):
        self.model = model
        self.client = genai.Client(
            api_key=os.getenv("gemini_api_key")
        )

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        content = response.text

        if not isinstance(content, str) or not content.strip():
            raise ValueError("LLM response content is empty or not a string")

        return content