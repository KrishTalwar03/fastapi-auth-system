from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError

# =========================
# CONFIG
# =========================

SECRET_KEY = "supersecretkey"   # move to env variable in production
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")


# =========================
# TOKEN CREATION
# =========================

def create_access_token(data: dict) -> str:
    """
    Creates a JWT access token.
    Expected data:
    {
        "sub": user email,
        "role": user role
    }
    """
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


# =========================
# CURRENT USER
# =========================

def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    """
    Decodes JWT and returns payload.
    Raises 401 if token is invalid or missing.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        # basic sanity check
        if "sub" not in payload or "role" not in payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )


# =========================
# ADMIN GUARD
# =========================

def admin_required(user: dict = Depends(get_current_user)) -> dict:
    """
    Allows access only to admin users.
    """
    if user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access only"
        )

    return user
