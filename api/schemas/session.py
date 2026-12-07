from pydantic import BaseModel, Field


class SessionRequest(BaseModel):
    username: str = Field(min_length=1, max_length=32)


class SessionResponse(BaseModel):
    user_id: str
    username: str
    normalized_username: str
    is_new_user: bool
