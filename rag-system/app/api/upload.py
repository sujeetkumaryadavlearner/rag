from fastapi import APIRouter, UploadFile
from app.services.extractor import ExtractorService
from app.services.chunking import ChunkerService
from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorStoreService

upload_router = APIRouter(prefix="/api")



@upload_router.post("/upload_pdf")
async def upload_file(file: UploadFile | None = None):

    if not file:
        return {"message": "No file sent"}

    extracted_text = ExtractorService(file.file, "pdf").extract()

    chunks = ChunkerService(extracted_text).chunk()

    embeddings = EmbeddingService(chunks).embed()

    vectors = embeddings.tolist()  ## embeddings are numpy arrays, convert to lst for storage

    vector_service = VectorStoreService(
        type="qdrant",
        collection_name="documents",
        vectors=vectors,
        payloads=chunks
    )

    result = vector_service.store()

    return {
        "message": "File processed successfully",
        "chunks": len(chunks),
        "store_result": result
    }


