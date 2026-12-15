from pydantic import BaseModel

class ProcessingRequestRead(BaseModel):
    title: str
    description: str
    date: str | None
