from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException

from app.atleta.models import AtletaModel
from app.atleta.schemas import Atleta, AtletaOut
from app.contrib.dependencies import DatabaseDependency

router = APIRouter()

@router.post("/", summary="Create a new athlete")
async def create_athlete(db: DatabaseDependency, atleta_in: Atleta = Body(...)):
    atleta_out = AtletaOut(id=uuid4(), **atleta_in.model_dump())
    atleta_model = AtletaModel(**atleta_out.model_dump())

    db.add(atleta_model)
    await db.commit()
    return atleta_out

@router.get("/{atleta_id}", summary="Get athlete by ID")
async def get_athlete(atleta_id: uuid4, db: DatabaseDependency):
    atleta = await db.get(AtletaModel, atleta_id)
    if not atleta:
        raise HTTPException(status_code=404, detail="Athlete not found")
    return AtletaOut(**atleta.model_dump())
@router.delete("/{atleta_id}", summary="Delete athlete by ID")
async def delete_athlete(atleta_id: uuid4, db: DatabaseDependency):
    atleta = await db.get(AtletaModel, atleta_id)
    if not atleta:
        raise HTTPException(status_code=404, detail="Athlete not found")
    await db.delete(atleta)
    await db.commit()
    return {"detail": "Athlete deleted successfully"}
@router.put("/{atleta_id}", summary="Update athlete by ID")
async def update_athlete(atleta_id: uuid4, atleta_in: Atleta, db: DatabaseDependency):
    atleta = await db.get(AtletaModel, atleta_id)
    if not atleta:
        raise HTTPException(status_code=404, detail="Athlete not found")
    atleta.nome = atleta_in.nome
    atleta.cpf = atleta_in.cpf
    atleta.idade = atleta_in.idade
    atleta.peso = atleta_in.peso
    atleta.altura = atleta_in.altura
    atleta.sexo = atleta_in.sexo
    atleta.categoria_id = atleta_in.categoria_id
    await db.commit()
    return AtletaOut(**atleta.model_dump())
@router.get("/", summary="List all athletes")
async def list_athletes(db: DatabaseDependency):
    atletas = await db.get_all(AtletaModel)
    return [AtletaOut(**atleta.model_dump()) for atleta in atletas]