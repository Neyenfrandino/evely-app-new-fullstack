import os
from jose import JWTError, jwt
from datetime import datetime, timedelta
from app.schemas.schemas import Token_data 

SECRET_KEY = os.environ["JWT_SECRET_KEY"]
if len(SECRET_KEY.encode("utf-8")) < 32:
    raise RuntimeError("JWT_SECRET_KEY must contain at least 32 bytes")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    to_code = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_code.update({"exp": expire})
    encoded_jwt = jwt.encode(to_code, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def verify_token(token: str, credentials_exception):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("username")
        if username is None:
            raise credentials_exception
        
        token_data = Token_data(username=username)
        return token_data
    except JWTError:
        return credentials_exception