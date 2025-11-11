from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException
from pydantic import UUID4

from app.categorias.models import CategoriaModel
from app.categorias.schemas import Categoria, CategoriaOut
from app.contrib.dependencies import DatabaseDependency

router = APIRouter()

@router.post("/", summary="Create a new category",
             response_model=CategoriaOut)
async def create_category(db: DatabaseDependency, categoria_in: Categoria = Body(...)):
    categoria_out = CategoriaOut(id=uuid4(), **categoria_in.model_dump())
    categoria_model = CategoriaModel(**categoria_out.model_dump())

    db.add(categoria_model)
    await db.commit()
    return categoria_out

@router.get("/{categoria_id}", summary="Get category by ID",
            response_model=CategoriaOut)
async def get_category(categoria_id: UUID4, db: DatabaseDependency):
    categoria = await db.get(CategoriaModel, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Category not found")
    return CategoriaOut(**categoria.model_dump())

@router.delete("/{categoria_id}", summary="Delete category by ID")
async def delete_category(categoria_id: UUID4, db: DatabaseDependency):
    categoria = await db.get(CategoriaModel, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Category not found")
    await db.delete(categoria)
    await db.commit()
    return {"detail": "Category deleted successfully"}

@router.put("/{categoria_id}", summary="Update category by ID",
            response_model=CategoriaOut)
async def update_category(categoria_id: UUID4, categoria_in: Categoria, db: DatabaseDependency):
    categoria = await db.get(CategoriaModel, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Category not found")
    categoria.nome = categoria_in.nome
    await db.commit()
    return CategoriaOut(**categoria.model_dump())

@router.get("/", summary="List all categories",
            response_model=list[CategoriaOut])
async def list_categories(db: DatabaseDependency):
    categorias = await db.get_all(CategoriaModel)
    return [CategoriaOut(**categoria.model_dump()) for categoria in categorias]