from typing import Annotated
from pydantic import Field
from workout_api.contrib.schemas import BaseSchema, OutMixin


class CategoriaSchema(BaseSchema):
    nome: Annotated[str, Field(
        description='Nome da Categoria',
        examples=['Scale'],
        max_length=10)]


class CategoriaIn(CategoriaSchema):
    pass


class CategoriaOut(CategoriaSchema, OutMixin):
    pass
