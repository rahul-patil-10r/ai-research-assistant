from app.domain.entities.document import Document,MetadataKey
from app.domain.entities.chunk import Chunk
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.infrastruture.rag.chuncking.chunker_service import Chunker_server


class Chunker(Chunker_server):
    def __init__(self,chunk_size:int,chunk_overlap:int):
        self.chunk_size=chunk_size
        self.chunk_overlap=chunk_overlap
        

            
    def chunk_doc(self,document:Document)->list[Chunk]:
        
        splitter=RecursiveCharacterTextSplitter(chunk_size=self.chunk_size,
                                                chunk_overlap=self.chunk_overlap)
        chunks=splitter.split_text(document.content)
        num=0
        all_chunks=[
            Chunk(
                id=f"{document.id}_chunk_{index}",
                document_id=document.id,
                content=chk,
                metadata={  
                    **document.metadata,
                    "chunk_index": str(index)
                    }
                ) 
        for index,chk in enumerate(chunks)
        ]
                
        return all_chunks

    