from app.infrastruture.llm.llm_service import OnlineLlmService,OllamaLLMService,GeminiLLMService

def test_online_llm_service():
    query = "What is RAG?"

    llm = GeminiLLMService()
    response = llm.generate(query)

    print("Response from GeminiLLMService:", response)
    assert isinstance(response, str)
    assert response.strip()