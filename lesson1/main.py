from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import User
from schemas import RegisterSchema, LoginSchema, UserResponse, TokenResponse
from services import register_service, login_service, get_profile_service

app = FastAPI()

Base.metadata.create_all(bind=engine)

security = HTTPBearer()

@app.post("/api/register/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(account: RegisterSchema, db: Session = Depends(get_db)):
    new_account = register_service(account, db)
    return new_account

@app.post("/api/login/", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(login_account: LoginSchema, db: Session = Depends(get_db)):
    login_data = login_service(login_account, db)
    return login_data

@app.get("/api/profile/", response_model=UserResponse, status_code=status.HTTP_200_OK)
def get_profile(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    profile = get_profile_service(credentials, db)
    return profile