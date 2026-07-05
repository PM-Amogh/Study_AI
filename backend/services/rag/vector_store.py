import chromadb
from chromadb.config import Settings
from config.settings import settings

class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=str(settings.VECTOR_DB_DIR))
        self.collection = self.client.get_or_create_collection("documents")

    async def add(self, documents: list, ids: list, embeddings: list):
        self.collection.add(documents=documents, ids=ids, embeddings=embeddings)

    async def query(self, query_embedding: list, n_results: int = 5) -> dict:
        return self.collection.query(query_embeddings=[query_embedding], n_results=n_results)

    async def delete(self, ids: list):
        self.collection.delete(ids=ids)

    async def get_all(self) -> dict:
        return self.collection.get()