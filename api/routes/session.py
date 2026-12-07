from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError

from datamodels.models import User, utc_now
from api.schemas.session import SessionRequest, SessionResponse

router = APIRouter(
    prefix="/sessions",
    tags=["sessions"],
)

def normalize_username(username: str) -> str:
    return username.strip().casefold()

@router.post("", response_model=SessionResponse)
async def start_session(
    payload: SessionRequest,
) -> SessionResponse:
    username = payload.username.strip()

    if not username:
        raise HTTPException(
            status_code=422,
            detail="Username cannot be empty",
        )

    normalized_username = normalize_username(username)

    user = await User.find_one(
        User.normalized_username == normalized_username
    )

    is_new_user = False

    if user is None:
        try:
            user = User(
                username=username,
                normalized_username=normalized_username,
            )
            await user.insert()
            is_new_user = True

        except DuplicateKeyError:
            # Another request created the same username
            # between our find and insert.
            user = await User.find_one(
                User.normalized_username == normalized_username
            )

            if user is None:
                raise

    user.last_seen_at = utc_now()
    await user.save()

    return SessionResponse(
        user_id=str(user.id),
        username=user.username,
        normalized_username=user.normalized_username,
        is_new_user=is_new_user,
    )
