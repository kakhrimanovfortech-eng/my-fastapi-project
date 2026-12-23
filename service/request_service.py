from datetime import datetime, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from repositories.ProcessingRequest import RequestRepository
from repositories.Table_Request import Requests
from schemas.ProcessingRequestCreate import ProcessingRequestCreate as ReqCreate


class RequestService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repository = RequestRepository(session)

    async def get_item(self, request_id: int) -> Requests | None:
        result = await self.repository.get_by_id(request_id)
        if result is None:
            raise KeyError
        return result

    async def write(self, request: ReqCreate):
        record = Requests(
            title=request.title.strip(),
            text=request.text,
            status="created",
            created_at=datetime.now(timezone.utc),
        )

        await self.repository.create(record)
        return record

    ###DANGER ZONE
    async def delete_all_entries(self):
        await self.repository.delete_all_entries()

    ###
