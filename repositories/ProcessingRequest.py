from sqlalchemy.ext.asyncio import AsyncSession

from repositories.Table_Request import Requests


class RequestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, request_id: int) -> Requests | None:
        return await self.session.get(Requests, request_id)
