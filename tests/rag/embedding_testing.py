from app.infrastruture.rag.embeddings.sentence_embedding_transformer import SentenceTransformerEmbedding


def test_single_embedding():
    service=SentenceTransformerEmbedding()
    vector=service.generate_embedding("what is rag?")

    assert isinstance(vector,list)
    assert len(vector)>0

def test_multiple_embedding():
    service=SentenceTransformerEmbedding()
    vectors=service.generate_embedding(["what is rag?","what is the use of vector database"])

    assert len(vectors) == 2
    assert all(isinstance(vector,list)for vector in vectors)

def test_embedding_dimension():
    service = SentenceTransformerEmbedding()

    vector1 = service.generate_embedding("Hello")
    vector2 = service.generate_embedding("World")

    assert len(vector1) == len(vector2)