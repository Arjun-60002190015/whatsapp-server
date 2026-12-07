# models.py

from datetime import datetime, timezone

from beanie import Document, Indexed, PydanticObjectId
from pydantic import BaseModel, Field
from pymongo import ASCENDING, DESCENDING, IndexModel


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Reaction(BaseModel):
    username: str
    emoji: str
    created_at: datetime = Field(default_factory=utc_now)


class User(Document):
    username: str
    normalized_username: Indexed(str, unique=True)

    created_at: datetime = Field(default_factory=utc_now)
    last_seen_at: datetime | None = None

    class Settings:
        name = "users"


class Conversation(Document):
    participants: list[str]
    participant_key: Indexed(str, unique=True)

    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)
    last_message_id: PydanticObjectId | None = None

    class Settings:
        name = "conversations"


class Message(Document):
    conversation_id: PydanticObjectId
    sender_username: str
    body: str

    client_message_id: str
    sent_at: datetime = Field(default_factory=utc_now)

    delivered_at: datetime | None = None
    read_at: datetime | None = None

    reactions: list[Reaction] = Field(default_factory=list)

    deleted_for_everyone_at: datetime | None = None
    deleted_for_everyone_by: str | None = None
    deleted_for_usernames: list[str] = Field(default_factory=list)

    class Settings:
        name = "messages"

        indexes = [
            IndexModel(
                [
                    ("conversation_id", ASCENDING),
                    ("sent_at", DESCENDING),
                ]
            ),
            IndexModel(
                [
                    ("sender_username", ASCENDING),
                    ("client_message_id", ASCENDING),
                ],
                unique=True,
            ),
        ]
