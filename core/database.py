from _collections_abc import AsyncGenerator

from sqlalchemy.exc import ArgumentError
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
    AsyncEngine,
)

from core.config import URL_DB

try:
    engine = create_async_engine(
        URL_DB,
        pool_pre_ping=True,
    )

except ArgumentError as e:
    raise RuntimeError(f"Неверный URL или драйвер для async-движка: {e}") from e

except ModuleNotFoundError as e:
    raise RuntimeError(f"Не установлен асинхронный драйвер БД: {e}") from e

# Фабрика сессий
AsyncSessionFactory = async_sessionmaker(
    engine,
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


async def create_tables(engine_: AsyncEngine) -> None:
    """
    Создаёт все таблицы, описанные в моделях, в базе данных.
    Использует run_sync для выполнения синхронного метода create_all
    внутри асинхронного соединения.
    """
    from repositories.Table_Request import Base

    async with engine_.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
