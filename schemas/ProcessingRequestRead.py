from datetime import datetime, timezone

from pydantic import BaseModel, Field, ConfigDict


class ProcessingRequestRead(BaseModel):
    id: int = Field(
        ge=1,
        le=9_223_372_036_854_775_807,
        description="ID Записи",
    )
    title: str = Field(
        min_length=1,
        max_length=150,
        description="Заголовок",
    )
    text: str = Field(
        min_length=1, max_length=10_000, description="Текст для обработки"
    )
    status: str = Field(
        default="created", min_length=1, max_length=20, description="Статус запроса"
    )
    created_at: datetime = Field(
        default=datetime.now(timezone.utc),
        description="Дата записи",
    )

    model_config = ConfigDict(from_attributes=True)
