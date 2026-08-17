from pydantic import BaseModel

class RegisterSchema(BaseModel):
    username: str
    hash_password: str
    
class LoginSchema(BaseModel):
    username: str
    hash_password: str    
    
class UserResponse(BaseModel):
    id: int
    username: str
    
class TokenResponse(BaseModel):
    access_token: str
    token_type: str