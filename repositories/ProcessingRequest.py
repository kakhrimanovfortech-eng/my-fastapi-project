from sqlalchemy.ext.asyncio import AsyncSession

from repositories.Table_Request import Requests


class RequestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, request_id: int) -> Requests | None:
        return await self.session.get(Requests, request_id)

    async def create(self, request: Requests):
        self.session.add(request)
        await self.session.flush()
        return await self.session.commit()

    ###DANGER ZONE
    async def delete_all_entries(self):
        await self.session.delete(Requests)
        await self.session.flush()
        return await self.session.commit()

    ###
