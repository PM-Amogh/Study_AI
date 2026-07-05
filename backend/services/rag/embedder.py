from sentence_transformers import SentenceTransformer
from config.settings import settings

class Embedder:
    def __init__(self):
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)

    async def embed(self, text: str) -> list:
        return self.model.encode(text).tolist()

    async def embed_batch(self, texts: list) -> list:
        return self.model.encode(texts).tolist()