
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import jwt
import time

SECRET_KEY = "SECRET123"
ALGORITHM = "HS256"
security = HTTPBearer()

def create_token(data: dict):
    data["exp"] = time.time() + 3600
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(credentials=Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")
