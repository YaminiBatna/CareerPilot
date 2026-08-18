from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from app.security.jwt import verify_access_token


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")


def get_current_user_id(
    token: str = Depends(oauth2_scheme)
) -> int:

    try:
        user_id = verify_access_token(token)
        return user_id

    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )