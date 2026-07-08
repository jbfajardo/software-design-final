import datetime
import jwt

SECRET_KEY = "super-secret-key-change-in-production"
ALGORITHM = "HS256"

def generate_token(user_id: str) -> str:
    """Generates a JWT token valid for 1 hour."""
    payload = {
        "sub": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1),
        "iat": datetime.datetime.utcnow()
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str) -> dict:
    """Verifies the token or returns None if invalid/expired."""
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.PyJWTError:
        return {}