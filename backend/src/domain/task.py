from datetime import datetime, date
from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field
from pydantic import field_validator
from src.infrastructure.utils import get_current_utc_time

class Task(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    description: str = Field(index=True)
    completion_date: date
    responsible: str
    creation_date: datetime = Field(default_factory=get_current_utc_time)

    @field_validator("description")
    @classmethod
    def description_must_not_be_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("description must not be empty")
        return v
