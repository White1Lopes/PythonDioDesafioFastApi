from typing import Annotated

from pydantic import UUID4, Field

from app.contrib.schemas import BaseSchema


class CentroTreinamento(BaseSchema):
    nome: Annotated[str, Field(description="Nome do centro de treinamento", examples=["Centro de Treinamento A"], max_length=20)]
    endereco: Annotated[str, Field(description="Endereço do centro de treinamento", examples=["Rua A, 123"], max_length=60)]
    proprietario: Annotated[str, Field(description="Nome do proprietário do centro de treinamento", examples=["João Silva"], max_length=30)]

class CentroTreinamentoOut(CentroTreinamento):
    id: Annotated[UUID4, Field(description="ID do centro de treinamento", examples=["550e8400-e29b-41d4-a716-446655440000"])]
