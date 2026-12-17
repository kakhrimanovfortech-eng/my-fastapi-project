from datetime import datetime, timezone

from pydantic import BaseModel, Field


class ProcessingRequestRead(BaseModel):
    id: int = Field(ge=1, le=50, description="ID Записи")
    title: str = Field(min_length=1, max_length=150, description="Заголовок")
    description: str | None = Field(
        default=None, min_length=0, max_length=10_000, description="Текст для обработки"
    )
    date: datetime = Field(
        default=datetime.now(timezone.utc), description="Дата записи"
    )
