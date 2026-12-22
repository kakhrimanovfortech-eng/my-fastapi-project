from datetime import datetime

from sqlalchemy import (
    BIGINT,
    DateTime,
    String,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Requests(Base):
    __tablename__ = "Requests"
    id: Mapped[int] = mapped_column(BIGINT, primary_key=True)
    text: Mapped[str] = mapped_column(String(10_000), nullable=False)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
