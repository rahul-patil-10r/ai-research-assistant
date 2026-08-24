import ollama 
import os
import requests
from dotenv import load_dotenv
from app.application.services.llm_service import LLMService
# from app.application.services.answer_generator import AnswerGenerator
# from app.domain.entities.source import Source,SourceType
# from app.domain.entities.research_query import ResearchQuery


load_dotenv()



class OllamaLLMService(LLMService):
    def generate(self,prompt:str)->str:
        response=ollama.chat(
            model="llama3:latest",
            messages=[
                    {
                        "role":"user",
                        "content":prompt
                    }
                ]
            )
        return response["message"]["content"]
        
        


class OnlineLlmService(LLMService):
    def generate(self, prompt):
        url = "https://router.huggingface.co/v1/chat/completions"
                
        headers = {
            "Authorization": f"Bearer {os.getenv('HFKey')}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "deepseek-ai/DeepSeek-V4-Pro",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
        
        response = requests.post(url, headers=headers, json=payload)
        
        
        
        
        response.raise_for_status()

        data = response.json()
                
        content = data["choices"][0]["message"]["content"]
        
        return content
        