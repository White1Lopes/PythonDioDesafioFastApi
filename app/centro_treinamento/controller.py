from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException
from pydantic import UUID4

from app.centro_treinamento.schemas import CentroTreinamento, CentroTreinamentoOut
from app.centro_treinamento.models import CentroTreinamentoModel
from app.contrib.dependencies import DatabaseDependency

router = APIRouter()

@router.post("/", summary="Create a new training center",
             response_model=CentroTreinamentoOut)
async def create_training_center(db: DatabaseDependency, centro_in: CentroTreinamento = Body(...)):
    centro_out = CentroTreinamentoOut(id=uuid4(), **centro_in.model_dump())
    centro_model = CentroTreinamentoModel(**centro_out.model_dump())

    db.add(centro_model)
    await db.commit()
    return centro_out

@router.get("/{centro_id}", summary="Get training center by ID",
            response_model=CentroTreinamentoOut)
async def get_training_center(centro_id: UUID4, db: DatabaseDependency):
    centro = await db.get(CentroTreinamentoModel, centro_id)
    if not centro:
        raise HTTPException(status_code=404, detail="Training center not found")
    return CentroTreinamentoOut(**centro.model_dump())

@router.delete("/{centro_id}", summary="Delete training center by ID")
async def delete_training_center(centro_id: UUID4, db: DatabaseDependency):
    centro = await db.get(CentroTreinamentoModel, centro_id)
    if not centro:
        raise HTTPException(status_code=404, detail="Training center not found")
    await db.delete(centro)
    await db.commit()
    return {"detail": "Training center deleted successfully"}

@router.put("/{centro_id}", summary="Update training center by ID",
            response_model=CentroTreinamentoOut)
async def update_training_center(centro_id: UUID4, centro_in: CentroTreinamento, db: DatabaseDependency):
    centro = await db.get(CentroTreinamentoModel, centro_id)
    if not centro:
        raise HTTPException(status_code=404, detail="Training center not found")
    centro.nome = centro_in.nome
    centro.endereco = centro_in.endereco
    centro.proprietario = centro_in.proprietario
    await db.commit()
    return CentroTreinamentoOut(**centro.model_dump())

@router.get("/", summary="List all training centers",
            response_model=list[CentroTreinamentoOut])
async def list_training_centers(db: DatabaseDependency):
    centros = await db.get_all(CentroTreinamentoModel)
    return [CentroTreinamentoOut(**centro.model_dump()) for centro in centros]