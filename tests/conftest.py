import shutil

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from pytest_alembic.config import Config
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.pool import StaticPool
from testcontainers.community.postgres import PostgresContainer

from api.main import app
from core.database import get_session
from repositories.Table_Request import Base
from tests.generators import (
    title_boundary_values,
    text_boundary_values,
    random_request_payload,
)

HAS_DOCKER = shutil.which("docker") is not None


@pytest.fixture
def alembic_config():
    return Config()


@pytest.fixture(scope="session")
def alembic_pg():
    if not HAS_DOCKER:
        pytest.skip("Docker недоступен — тесты миграций на PostgreSQL пропущены")
    with PostgresContainer("postgres:16-alpine") as pg:
        yield pg


@pytest.fixture
def alembic_engine(alembic_pg):
    engine = create_engine(alembic_pg.get_connection_url())
    yield engine
    engine.dispose()


@pytest.fixture
def make_payload():
    """Фабрика: make_payload(seed=42) → dict."""

    def _make(seed: int | None = None) -> dict:
        return random_request_payload(seed=seed)

    return _make


@pytest.fixture(
    params=title_boundary_values(), ids=lambda v: f"len={len(v)}-{v[:10]!r}"
)
def boundary_title(request):
    return request.param


@pytest.fixture(params=text_boundary_values(), ids=lambda v: f"len={len(v)}-{v[:10]!r}")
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


@pytest_asyncio.fixture
async def client(session):
    async def _override_get_session():
        yield session

    app.dependency_overrides[get_session] = _override_get_session

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()
