from datetime import datetime, timezone
from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship
from sqlalchemy import Column, DateTime, func


# ------------------ User Table ------------------
class User(SQLModel, table=True):
    __tablename__ = "user"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    # one-to-many relationship with Message
    messages: List["Message"] = Relationship(back_populates="author")


# ------------------ Session Table ------------------
class SessionTable(SQLModel, table=True):
    __tablename__ = "session_table"

    id: Optional[int] = Field(default=None, primary_key=True)
    channel_id: str
    is_dm: bool
    deleted: bool = Field(default=False)

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            server_default=func.now(),
            onupdate=func.now(),
        )
    )

    # one-to-many relationship with Message
    messages: List["Message"] = Relationship(back_populates="session")


# ------------------ Message Table ------------------
class Message(SQLModel, table=True):
    __tablename__ = "message"

    id: Optional[int] = Field(default=None, primary_key=True)
    text: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    # foreign keys
    session_id: Optional[int] = Field(default=None, foreign_key="session_table.id")
    author_id: Optional[int] = Field(default=None, foreign_key="user.id")

    # relationships
    session: Optional[SessionTable] = Relationship(back_populates="messages")
    author: Optional[User] = Relationship(back_populates="messages")
