import bcrypt
import jwt

from datetime import datetime, timedelta, timezone

SECRET_KEY = "aduma1234@."
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def hash_password(password: str):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode(), salt)
    return hashed_password.decode()

def verify_password(plain_password: str, hashed_password: str):
    plain_pass = plain_password.encode()
    hashed_pass = hashed_password.encode()
    return bcrypt.checkpw(plain_pass, hashed_pass)

def create_access_token(data: dict, expires_minutes: int):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

def decode_access_token(token: str):
    payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    return payload