from .embedder import Embedder
from .vector_store import VectorStore

class Retriever:
    def __init__(self):
        self.embedder = Embedder()
        self.vector_store = VectorStore()

    async def get_relevant_docs(self, query: str, top_k: int = 5) -> list:
        try:
            query_embedding = await self.embedder.embed(query)
            results = await self.vector_store.query(query_embedding, top_k)
            docs = results.get("documents", [])
            if docs and isinstance(docs[0], list):
                return docs[0]
            return docs
        except Exception as e:
            return []

    async def get_context(self, query: str) -> str:
        try:
            docs = await self.get_relevant_docs(query)
            return "\n\n".join(docs) if docs else ""
        except Exception:
            return ""