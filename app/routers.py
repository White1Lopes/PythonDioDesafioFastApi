from fastapi import APIRouter
from app.atleta.controller import router as atleta_router
from app.categorias.controller import router as categoria_router

api_router = APIRouter()
api_router.include_router(atleta_router, prefix="/atletas", tags=["Atletas"])
api_router.include_router(categoria_router, prefix="/categorias", tags=["Categorias"])