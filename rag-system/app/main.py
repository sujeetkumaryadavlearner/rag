from fastapi import FastAPI
from app.api.router import api_router

app = FastAPI(title="RAG System")

app.include_router(api_router)


@app.get('/')
def health():
    return {"status": "ok"}
