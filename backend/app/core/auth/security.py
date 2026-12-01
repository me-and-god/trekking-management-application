import jwt
from datetime import datetime, timedelta, timezone

from app.core.auth.config import settings



# create access token
def create_access_token( Id: str, role: str):

    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    payload = {
        "sub": Id,
        "role": role,
        "exp": expire
    }

    return jwt.encode(payload, settings.JWT_SECRET_KEY,algorithm=settings.ALGORITHM)




# decode access token
def decode_access_token(token: str):
    try:
        return jwt.decode(
            token, settings.JWT_SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
    except jwt.InvalidTokenError:
        return None