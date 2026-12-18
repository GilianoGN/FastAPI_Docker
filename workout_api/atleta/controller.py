from datetime import datetime, timezone
from uuid import uuid4
from fastapi import APIRouter, Body, status, HTTPException
from pydantic import UUID4
from workout_api.atleta.models import AtletaModel
from workout_api.atleta.schemas import AtletaIn, AtletaOut, AtletaUpdate
from workout_api.categoria.models import CategoriaModel
from workout_api.centro.models import CentroModel
from workout_api.contrib.repository.dependencies import DatabaseDependency
from sqlalchemy.future import select


atleta_Router = APIRouter()


@atleta_Router.post(
    '/',
    summary='Criar novo atleta',
    status_code=status.HTTP_201_CREATED,
    response_model=AtletaOut,
)
async def post(
    db_session: DatabaseDependency,
    atleta_in: AtletaIn = Body(...)
) -> AtletaOut:
    categoria_nome = atleta_in.categoria.nome
    categoria = (await db_session.execute(select(
        CategoriaModel).filter_by(nome=categoria_nome))).scalars().first()
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'A categoria {categoria_nome} não foi encontrada.'
        )

    centro_nome = atleta_in.centro.nome
    centro = (await db_session.execute(select(
        CentroModel).filter_by(nome=centro_nome))).scalars().first()
    if not centro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'O centro de treinamento {centro_nome} não foi encontrado.'
        )

    atleta_cpf = atleta_in.cpf
    atleta = (await db_session.execute(select(
        AtletaModel).filter_by(cpf=atleta_cpf))).scalars().first()
    if atleta:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f'Atleta com cpf {atleta_cpf} já existe.'
        )

    try:
        atleta_out = AtletaOut(
            id=uuid4(),
            created_at=datetime.now(timezone.utc).replace(tzinfo=None),
            **atleta_in.model_dump()
        )
        atleta_model = AtletaModel(**atleta_out.model_dump(
            exclude={'categoria', 'centro'}
        ))
        atleta_model.categoria_id = categoria.pk_id
        atleta_model.centro_treinamento_id = centro.pk_id

        db_session.add(atleta_model)
        await db_session.commit()
    except Exception:
        await db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail='Ocorreu um erro ao inserir os dados no banco.'
        )

    return atleta_out


@atleta_Router.get(
    '/',
    summary='Consultar todos os atletas',
    status_code=status.HTTP_200_OK,
    response_model=list[AtletaOut],
)
async def query(db_session: DatabaseDependency) -> list[AtletaOut]:
    atletas: list[AtletaOut] = (
        await db_session.execute(select(AtletaModel))).scalars().all()
    return [AtletaOut.model_validate(atleta) for atleta in atletas]


@atleta_Router.get(
    '/{id}',
    summary='Consultar atleta pelo id',
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)
async def query_id(id: UUID4, db_session: DatabaseDependency) -> AtletaOut:
    atleta: AtletaOut = (
        await db_session.execute(
            select(AtletaModel).filter_by(id=id))).scalars().first()
    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Atleta não encontrado no id: {id}'
        )

    return atleta


@atleta_Router.patch(
    '/{id}',
    summary='Editar um Atleta pelo id',
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)
async def update(
    id: UUID4,
    db_session: DatabaseDependency,
    atleta_up: AtletaUpdate = Body(...)
) -> AtletaOut:
    atleta: AtletaOut = (
        await db_session.execute(
            select(AtletaModel).filter_by(id=id))).scalars().first()
    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Atleta não encontrado no id: {id}'
        )

    atleta_update = atleta_up.model_dump(exclude_unset=True)

    if 'categoria' in atleta_update:
        categoria_nome = atleta_update.pop('categoria')['nome']
        categoria = (
            await db_session.execute(
                select(CategoriaModel).filter_by(nome=categoria_nome)
            )
        ).scalars().first()
        if not categoria:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f'A categoria {categoria_nome} não foi encontrada.',
            )
        atleta.categoria_id = categoria.pk_id

    if 'centro' in atleta_update:
        centro_nome = atleta_update.pop('centro')['nome']
        centro = (
            await db_session.execute(
                select(CentroModel).filter_by(nome=centro_nome)
            )
        ).scalars().first()
        if not centro:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f'O centro de treinamento {
                    centro_nome} não foi encontrado.',
            )
        atleta.centro_treinamento_id = centro.pk_id

    for key, value in atleta_update.items():
        setattr(atleta, key, value)

    try:
        await db_session.commit()
        await db_session.refresh(atleta)
    except Exception:
        await db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail='Ocorreu um erro ao atualizar os dados no banco.',
        )

    return atleta


@atleta_Router.delete(
    '/{id}',
    summary='Deletar atleta pelo id.',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_id(id: UUID4, db_session: DatabaseDependency) -> None:
    atleta: AtletaOut = (
        await db_session.execute(
            select(AtletaModel).filter_by(id=id))).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Atleta não encontrado no id: {id}'
        )

    await db_session.delete(atleta)
    await db_session.commit()
