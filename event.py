import datetime
from enum import Enum
from sqlalchemy import table
from sqlmodel import SQLModel, Field


class EventStatus(str,Enum):
    NEW = "NEW"
    PROCESSED = "PROCESSED"
    FAILED = "FAILED"

class Event(SQLModel , table = True):
    id: str = Field(primary_key=True)
    title:str
    url: str
    source: str
    published_at: datetime.datetime | None
    summary:  str
    ingested_at: datetime.datetime = Field(default_factory=datetime.datetime.now)
    status: EventStatus = Field(default=EventStatus.NEW, index=True)

