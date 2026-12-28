from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_session
from schemas.ProcessingRequestCreate import ProcessingRequestCreate as ReqCreate
from schemas.ProcessingRequestRead import ProcessingRequestRead as ReqRead
from service.request_service import RequestService as ReqService

app = FastAPI()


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
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Запрос не найден") from exc


@app.post("/requests", response_model=ReqRead, status_code=201)
async def create_request(
    request: ReqCreate,
    session: AsyncSession = Depends(get_session),
):
    service = ReqService(session)

    record = ReqCreate(
        title=request.title,
        text=request.text,
    )

    return await service.write(record)


# @app.get("/del/{switcher}")
# async def delete_request(
#    switcher: int,
#    session: AsyncSession = Depends(get_session),
# ):
#    if switcher:
#        service = ReqService(session)
#        await service.delete_all_entries()
#        return {"status": "deleted"}

#    return {"status": "skipped"}
