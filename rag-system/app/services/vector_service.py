from abc import ABC, abstractmethod
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import uuid


class VectorStore(ABC):
    @abstractmethod
    def store(self):
        pass

    @abstractmethod
    def search(self):
        pass


class QdrantVectorStore(VectorStore):
    def __init__(
        self,
        collection_name,
        vectors=None,
        payloads=None,
        query_vector=None,
        top_k=5,
        host="localhost",
        port=6333
    ):
        self.collection_name = collection_name
        self.vectors = vectors
        self.payloads = payloads
        self.query_vector = query_vector
        self.top_k = top_k
        self.client = QdrantClient(host=host, port=port)

    def store(self):
        points = []

        for vector, payload in zip(self.vectors, self.payloads):
            points.append(
                PointStruct(
                    id=str(uuid.uuid4()),
                    vector=vector,
                    payload={"text": payload}
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

        return {"status": "stored successfully", "count": len(points)}

    def search(self):
        response = self.client.query_points(
            collection_name=self.collection_name,
            query=self.query_vector,
            limit=self.top_k,
            with_payload=True
        )

        results = []
        for point in response.points:
            results.append({
                "text": point.payload["text"],
                "score": point.score
            })

        return results


class VectorStoreFactory:

    @staticmethod
    def get_vector_store(type, **kwargs):
        if type == "qdrant":
            return QdrantVectorStore(**kwargs)

        raise ValueError("Unsupported vector store type")


class VectorStoreService:
    def __init__(self, type="qdrant", **kwargs):
        self.type = type
        self.kwargs = kwargs

    def store(self):
        store = VectorStoreFactory.get_vector_store(self.type, **self.kwargs)
        return store.store()

    def search(self):
        store = VectorStoreFactory.get_vector_store(self.type, **self.kwargs)
        return store.search()