from _collections_abc import AsyncGenerator

from sqlalchemy.exc import ArgumentError
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)

from core.config import URL_DB

try:
    async_engine = create_async_engine(
        URL_DB,
        pool_pre_ping=True,
    )

except ArgumentError as e:
    raise RuntimeError(f"Неверный URL или драйвер для async-движка: {e}") from e

except ModuleNotFoundError as e:
    raise RuntimeError(f"Не установлен асинхронный драйвер БД: {e}") from e

# Фабрика сессий
AsyncSessionFactory = async_sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False,  # объекты не «протухают» после commit
    autoflush=False,  # контроль сброса на диск берём на себя
)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionFactory() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()
