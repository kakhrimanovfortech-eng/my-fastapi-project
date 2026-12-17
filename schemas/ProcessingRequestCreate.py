from pydantic import BaseModel, ConfigDict, Field


class ProcessingRequestCreate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=150, description="Заголовок")
    description: str | None = Field(
        default=None, min_length=0, max_length=10_000, description="Текст для обработки"
    )
