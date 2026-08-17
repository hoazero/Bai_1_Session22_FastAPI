from fastapi import HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
import jwt
from models import User
from schemas import LoginSchema
from security import hash_password, verify_password, create_access_token, decode_access_token, ACCESS_TOKEN_EXPIRE_MINUTES

def register_service(account, db: Session):
    exists_user = db.query(User).filter(User.username == account.username).first()
    if exists_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )
    new_account = User(
        username=account.username,
        hash_password=hash_password(account.hash_password)
    )
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    return new_account

def login_service(login_account: LoginSchema, db: Session):
    user = db.query(User).filter(User.username == login_account.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    
    if not verify_password(login_account.hash_password, user.hash_password):
        raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Incorrect username or password"
                )
        
    token = create_access_token(
        data={
            "sub": user.username
        },
        expires_minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    return {
        "access_token": token,
        "token_type": "bearer"
    }

def get_profile_service(credentials: HTTPAuthorizationCredentials, db: Session):
    try:
        payload = decode_access_token(credentials.credentials)
        username = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user