from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import engine, create_tables, get_session
from repositories import ProcessingRequest as db
from schemas.ProcessingRequestCreate import ProcessingRequestCreate as ReqCreate
from schemas.ProcessingRequestRead import ProcessingRequestRead as ReqRead
from service.request_service import RequestService as ReqService


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables(engine)
    print("Таблицы готовы.")
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/requests/{request_id}", response_model=ReqRead)
async def read_request(
    request_id: int,
    session: AsyncSession = Depends(get_session),
):
    service = ReqService(session)
    try:
        return await service.get_item(request_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Запрос не найден")


@app.post("/requests", response_model=ReqRead, status_code=201)
def create_request(request: ReqCreate) -> ReqRead | None:
    next_id: int = max(db.db.keys(), default=0) + 1

    format_title: str = request.title.strip()

    record = ReqRead(
        id=next_id,
        title=format_title,
        text=request.text,
        created_at=datetime.now(timezone.utc),
    )

    db.db[next_id] = record

    return record
