# backend/schemas/auth.py
from pydantic import BaseModel, EmailStr
from models.user import RoleEnum

# For creating a new user
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    blood_group: str
    role: RoleEnum

# For logging in
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# For displaying user info in responses
class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: RoleEnum

    class Config:
        from_attributes = True

# For the JWT token response
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

# For decoding the token payload
class TokenData(BaseModel):
    id: int | None = None