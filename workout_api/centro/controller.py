from datetime import datetime
from uuid import uuid4
from fastapi import APIRouter, Body, status, HTTPException
from pydantic import UUID4
from workout_api.centro.models import CentroModel
from workout_api.centro.schemas import CentroOut, CentroIn
from workout_api.contrib.repository.dependencies import DatabaseDependency
from sqlalchemy.future import select


centro_Router = APIRouter()


@centro_Router.post(
    '/',
    summary='Criar novo Centro de Treinamento',
    status_code=status.HTTP_201_CREATED,
    response_model=CentroOut
)
async def post(
    db_session: DatabaseDependency,
    centro_in: CentroIn = Body(...)
) -> CentroOut:
    centro_out = CentroOut(
        id=uuid4(),
        created_at=datetime.utcnow(),
        ** centro_in.model_dump(),
    )
    centro_model = CentroModel(**centro_out.model_dump())
    db_session.add(centro_model)
    await db_session.commit()

    return centro_out


@centro_Router.get(
    '/',
    summary='Consultar todos os Centros de Treinamento',
    status_code=status.HTTP_200_OK,
    response_model=list[CentroOut],
)
async def query(db_session: DatabaseDependency) -> list[CentroOut]:
    centros: list[CentroOut] = (
        await db_session.execute(select(CentroModel))).scalars().all()
    return centros


@centro_Router.get(
    '/{id}',
    summary='Consultar centro de treinamento pelo id',
    status_code=status.HTTP_200_OK,
    response_model=CentroOut,
)
async def query_id(id: UUID4, db_session: DatabaseDependency) -> CentroOut:
    centro: CentroOut = (
        await db_session.execute(
            select(CentroModel).filter_by(id=id))).scalars().first()
    if not centro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Centro de Treinamento não encontrado no id: {id}'
        )

    return centro


@centro_Router.delete(
    '/{id}',
    summary='Deletar centro de treinamento pelo id',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_id(id: UUID4, db_session: DatabaseDependency) -> None:
    centro: CentroOut = (
        await db_session.execute(
            select(CentroModel).filter_by(id=id))).scalars().first()
    if not centro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Centro de treinamento não encontrada no id: {id}'
        )

    await db_session.delete(centro)
    await db_session.commit()
