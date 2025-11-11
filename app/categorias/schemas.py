from typing import Annotated

from pydantic import UUID4, Field
from app.contrib.schemas import BaseSchema


class Categoria(BaseSchema):
    nome: Annotated[str, Field(max_length=10, description="Nome da categoria", examples=["Eletrônicos", "Roupas"])]

class CategoriaOut(Categoria):
    id: Annotated[UUID4, Field(description="ID da categoria", examples=[1])]