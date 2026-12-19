from typing import Annotated, Optional
from pydantic import Field, PositiveFloat
from workout_api.contrib.schemas import BaseSchema, OutMixin
from workout_api.categoria.schemas import CategoriaIn
from workout_api.centro.schemas import CentroAtleta


class AtletaSchema(BaseSchema):
    nome: Annotated[str, Field(
        description='Nome do atleta',
        examples=['Joao'],
        max_length=50)]
    cpf: Annotated[str, Field(
        description='CPF do atleta',
        examples=['12345678900'],
        max_length=11)]
    idade: Annotated[int, Field(
        description='Idade do atleta',
        examples=[25])]
    peso: Annotated[PositiveFloat, Field(
        description='Peso do atleta',
        examples=[75.5])]
    altura: Annotated[PositiveFloat, Field(
        description='Altura do atleta',
        examples=[1.70])]
    sexo: Annotated[str, Field(
        description='Sexo do atleta',
        examples=['M'],
        max_length=1)]
    categoria: Annotated[CategoriaIn, Field(
        description='Categoria do atleta')]
    centro: Annotated[CentroAtleta, Field(
        description='Centro de treinamento do atleta')]


class AtletaIn(AtletaSchema):
    pass


class AtletaOut(AtletaSchema, OutMixin):
    pass


class AtletaUpdate(BaseSchema):
    nome: Annotated[Optional[str], Field(
        None,
        description='Nome do atleta',
        examples=['Joao'],
        max_length=50)]
    idade: Annotated[Optional[int], Field(
        None,
        description='Idade do atleta',
        examples=[25])]
    peso: Annotated[Optional[PositiveFloat], Field(
        None,
        description='Peso do atleta',
        examples=[75.5])]
    altura: Annotated[Optional[PositiveFloat], Field(
        None,
        description='Altura do atleta',
        examples=[1.70])]
    categoria: Annotated[Optional[CategoriaIn], Field(
        None,
        description='Categoria do atleta')]
    centro: Annotated[Optional[CentroAtleta], Field(
        None,
        description='Centro de treinamento do atleta')]
