from fastapi import APIRouter
from .upload import  upload_router
from .chat import router as chat_router

api_router = APIRouter()

api_router.include_router(upload_router)
api_router.include_router(chat_router)
