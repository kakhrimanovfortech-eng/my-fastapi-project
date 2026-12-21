from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException

from repositories import ProcessingRequest as db
from schemas.ProcessingRequestCreate import ProcessingRequestCreate as ReqCreate
from schemas.ProcessingRequestRead import ProcessingRequestRead as ReqRead

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/requests/{request_id}", response_model=ReqRead)
def read_request(request_id: int):
    try:
        return db.db[request_id]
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
