from typing import Annotated
from pydantic import Field
from workout_api.contrib.schemas import BaseSchema, OutMixin


class CentroSchema(BaseSchema):
    nome: Annotated[str, Field(
        description='Nome do centro de treinamento',
        examples=['CT King'],
        max_length=20)]
    endereco: Annotated[str, Field(
        description='endereço do centro de treinamento',
        examples=['Rua X, Q02'],
        max_length=60)]
    proprietario: Annotated[str, Field(
        description='Proprietario do centro de treinamento',
        examples=['Marcos'],
        max_length=30)]


class CentroAtleta(BaseSchema):
    nome: Annotated[str, Field(
        description='Nome do centro de treinamento',
        examples=['CT King'],
        max_length=20)]


class CentroIn(CentroSchema):
    pass


class CentroOut(CentroSchema, OutMixin):
    pass
