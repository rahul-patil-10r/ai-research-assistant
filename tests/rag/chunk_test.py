from app.domain.entities.document import Document,MetadataKey
from app.infrastruture.rag.chuncking.chunker import Chunker


def create_document():
    return Document(
        id="doc_001",
        content=("This is a sample research document. " * 100),
        metadata={
            MetadataKey.TITLE: "Test Research",
            MetadataKey.URL: "https://example.com",
            MetadataKey.SOURCE_TYPE: "web",
        },
    )


def test_chunker_creates_multiple_chunks():
    document = create_document()

    chunker = Chunker(
        chunk_size=100,
        chunk_overlap=20
    )

    chunks = chunker.chunk_doc(document)

    assert len(chunks) > 1


def test_chunk_metadata_is_preserved():
    document = create_document()

    chunker = Chunker(
        chunk_size=100,
        chunk_overlap=20
    )

    chunks = chunker.chunk_doc(document)

    for chunk in chunks:
        assert chunk.metadata[MetadataKey.TITLE] == "Test Research"
        assert chunk.metadata[MetadataKey.URL] == "https://example.com"
        assert chunk.metadata[MetadataKey.SOURCE_TYPE] == "web"


def test_chunk_document_id_is_preserved():
    document = create_document()

    chunker = Chunker(
        chunk_size=100,
        chunk_overlap=20
    )

    chunks = chunker.chunk_doc(document)

    for chunk in chunks:
        assert chunk.document_id == document.id


def test_chunk_ids_are_unique():
    document = create_document()

    chunker = Chunker(
        chunk_size=100,
        chunk_overlap=20
    )

    chunks = chunker.chunk_doc(document)

    ids = [chunk.id for chunk in chunks]

    assert len(ids) == len(set(ids))


def test_chunk_indexes_are_correct():
    document = create_document()

    chunker = Chunker(
        chunk_size=100,
        chunk_overlap=20
    )

    chunks = chunker.chunk_doc(document)

    indexes = [
        chunk.metadata["chunk_index"]
        for chunk in chunks
    ]

    assert indexes == [str(i) for i in range(len(chunks))]