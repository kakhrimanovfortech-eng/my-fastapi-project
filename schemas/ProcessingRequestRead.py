from pydantic import BaseModel
from datetime import datetime

class ReqRead(BaseModel):
    id: int
    title: str
    description: str
    date: datetime | None
