from pydantic import BaseModel, EmailStr

from app.core.enums import UserRole


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    role: UserRole


class UserResponse(BaseModel):
    id: str
    email: EmailStr
    role: UserRole

    class Config:
        from_attributes = True
