from app.infrastruture.dependency_injection import DependencyInjectionContainer

DI = DependencyInjectionContainer()
research_pipeline = DI.get_research_pipeline()
query = "What is rag"

answer = research_pipeline.generate_research_answer(query=query, top_k=5)

print(answer)
