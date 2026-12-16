from pydantic import BaseModel, ConfigDict, Field

class ReqCreate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=10_000, description="Текст для обработки")
    description: str

