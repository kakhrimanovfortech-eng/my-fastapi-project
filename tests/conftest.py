import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.pool import StaticPool

from repositories.Table_Request import Base
from tests.generator import (
    boundary_title_values,
    boundary_text_values,
    random_request_payload,
)


@pytest.fixture
def make_payload():
    """Фабрика: make_payload(seed=42) → dict."""

    def _make(seed: int | None = None) -> dict:
        return random_request_payload(seed=seed)

    return _make


@pytest.fixture(params=boundary_title_values(), ids=lambda v: f"len={len(v)}")
def boundary_title(request):
    return request.param


@pytest.fixture(params=boundary_text_values(), ids=lambda v: f"len={len(v)}")
def boundary_text(request):
    return request.param


@pytest_asyncio.fixture(scope="function")
async def engine():
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def session(engine):
    maker = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with maker() as s:
        yield s
