from fastapi import APIRouter
from workout_api.atleta.controller import atleta_Router
from workout_api.categoria.controller import categoria_Router
from workout_api.centro.controller import centro_Router


api_router = APIRouter()

api_router.include_router(
    atleta_Router,
    prefix='/atletas',
    tags=['atletas']
)
api_router.include_router(
    categoria_Router,
    prefix='/categorias',
    tags=['categorias']
)
api_router.include_router(
    centro_Router,
    prefix='/centrostreinamento',
    tags=['centrostreinamento']
)
