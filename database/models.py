from datetime import datetime, timezone
from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship, create_engine, Session
from sqlalchemy import Column, DateTime, func

# ------------------ Session Table ------------------
class SessionTable(SQLModel, table=True):
    __tablename__ = "session_table"

    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            server_default=func.now(),
            onupdate=func.now(),
        )
    )

    channel_id: str
    is_dm: bool
    deleted: bool = Field(default=False)
    
    messages: List["Message"] = Relationship(back_populates="session")


# ------------------ Message Table ------------------
class Message(SQLModel, table=True):
    __tablename__ = "message"

    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    author: str
    text: str

    session_id: Optional[int] = Field(default=None, foreign_key="session_table.id")
    session: Optional[SessionTable] = Relationship(back_populates="messages")

