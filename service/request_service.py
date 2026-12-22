from sqlalchemy.ext.asyncio import AsyncSession

from repositories.ProcessingRequest import RequestRepository
from repositories.Table_Request import Requests


class RequestService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repository = RequestRepository(session)

    async def get_item(self, request_id: int) -> Requests | None:
        result = await self.repository.get_by_id(request_id)
        if result is None:
            raise KeyError
        return result
