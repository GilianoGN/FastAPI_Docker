from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from workout_api.configs.settings import setting


engine = create_async_engine(setting.DB_URL, echo=False)
async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)
pool_pre_ping=True


async def get_session() -> AsyncGenerator:
    async with async_session() as session:
        yield session
