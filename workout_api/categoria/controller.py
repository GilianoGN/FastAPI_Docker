from datetime import datetime
from uuid import uuid4
from fastapi import APIRouter, Body, status, HTTPException
from pydantic import UUID4
from workout_api.categoria.models import CategoriaModel
from workout_api.categoria.schemas import CategoriaIn, CategoriaOut
from workout_api.contrib.repository.dependencies import DatabaseDependency
from sqlalchemy.future import select


categoria_Router = APIRouter()


@categoria_Router.post(
    '/',
    summary='Criar nova categoria',
    status_code=status.HTTP_201_CREATED,
    response_model=CategoriaOut,
)
async def post(
    db_session: DatabaseDependency,
    categoria_in: CategoriaIn = Body(...)
) -> CategoriaOut:
    categoria_out = CategoriaOut(
        id=uuid4(),
        created_at=datetime.utcnow(),
        **categoria_in.model_dump()
    )
    categoria_model = CategoriaModel(**categoria_out.model_dump())
    db_session.add(categoria_model)
    await db_session.commit()

    return categoria_out


@categoria_Router.get(
    '/',
    summary='Consultar todas as categorias',
    status_code=status.HTTP_200_OK,
    response_model=list[CategoriaOut],
)
async def query(db_session: DatabaseDependency) -> list[CategoriaOut]:
    categorias: list[CategoriaOut] = (
        await db_session.execute(select(CategoriaModel))).scalars().all()
    return categorias


@categoria_Router.get(
    '/{id}',
    summary='Consultar categoria pelo id',
    status_code=status.HTTP_200_OK,
    response_model=CategoriaOut,
)
async def query_id(id: UUID4, db_session: DatabaseDependency) -> CategoriaOut:
    categoria: CategoriaOut = (
        await db_session.execute(
            select(CategoriaModel).filter_by(id=id))).scalars().first()
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Categoria não encontrada no id: {id}'
        )

    return categoria


@categoria_Router.delete(
    '/{id}',
    summary='Deletar categoria pelo id',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_id(id: UUID4, db_session: DatabaseDependency) -> None:
    categoria: CategoriaOut = (
        await db_session.execute(
            select(CategoriaModel).filter_by(id=id))).scalars().first()
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Categoria não encontrada no id: {id}'
        )

    await db_session.delete(categoria)
    await db_session.commit()
