from pydantic import BaseModel, ConfigDict, Field, field_validator


class ProcessingRequestCreate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title: str = Field(
        min_length=1,
        max_length=150,
        description="Заголовок",
    )
    text: str = Field(
        min_length=1,
        max_length=10_000,
    )

    @field_validator("text")
    @classmethod
    def validate_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Текст не может состоять только из пробелов")

        return value
