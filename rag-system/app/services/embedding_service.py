from abc import ABC, abstractmethod
from sentence_transformers import SentenceTransformer


class Embedding(ABC):
    @abstractmethod
    def embed(self):
        pass


class LocalEmbedding(Embedding):
    def __init__(self, texts, model_name="all-MiniLM-L6-v2"):
        self.texts = texts
        self.model = SentenceTransformer(model_name)

    def embed(self):
        embeddings = self.model.encode(self.texts)
        return embeddings


class EmbeddingFactory:

    @staticmethod
    def get_embedding(type, texts):
        if type == "local":
            return LocalEmbedding(texts)

        raise ValueError("Unsupported embedding type")


class EmbeddingService:
    def __init__(self, texts, type="local"):
        self.texts = texts
        self.type = type

    def embed(self):
        embedding_model = EmbeddingFactory.get_embedding(self.type, self.texts)
        vectors = embedding_model.embed()
        return vectors