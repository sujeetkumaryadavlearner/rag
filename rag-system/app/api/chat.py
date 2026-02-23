
from fastapi import APIRouter
from app.services.embedding_service import EmbeddingFactory
from app.services.vector_service import VectorStoreService
from app.services.llm_service import LLMFactory, LLMService

from dotenv import load_dotenv
load_dotenv()

router = APIRouter()


@router.post('/chat')
async def chat_endpoint(message: dict):
    return {"reply": "This is a stub response", "received": message}


@router.post('/search')
async def search_endpoint(payload: dict):
    query = payload.get("query")
    if not query:
        return {"error": "Missing 'query' in request body"}

    embedding_service = EmbeddingFactory.get_embedding("local", [query])
    query_vector = embedding_service.embed()[0].tolist()

    vector_service = VectorStoreService(
        type="qdrant",
        collection_name="documents",
        query_vector=query_vector,
        top_k=5
    )

    results = vector_service.search()
    answer=LLMService(
        type="groq",
        question=query,
        chunks=[r["text"] for r in results]
    ).generate()

    return {"results": results, "answer": answer}
