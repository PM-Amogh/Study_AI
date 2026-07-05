from pathlib import Path
from .embedder import Embedder
from .vector_store import VectorStore
from services.document_processing.processor_factory import ProcessorFactory

class RAGPipeline:
    def __init__(self):
        self.embedder = Embedder()
        self.vector_store = VectorStore()

    async def add_document(self, file_path: str, filename: str):
        processor = ProcessorFactory.get_processor(filename)
        text = await processor.extract_text(Path(file_path))
        
        chunks = self._chunk_text(text)
        embeddings = await self.embedder.embed_batch(chunks)
        
        await self.vector_store.add(chunks, [f"{filename}_{i}" for i in range(len(chunks))], embeddings)

    async def remove_document(self, filename: str):
        all_data = await self.vector_store.get_all()
        ids_to_delete = [id for id in all_data.get("ids", []) if id.startswith(filename)]
        if ids_to_delete:
            await self.vector_store.delete(ids_to_delete)

    def _chunk_text(self, text: str, chunk_size: int = 500) -> list:
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        return chunks