from pydantic import BaseModel, EmailStr, field_serializer
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    created_at: datetime

    @field_serializer('created_at')
    def serialize_datetime(self, dt: datetime, _info):
        return dt.strftime("%H:%M:%S %d/%m/%Y")

    class Config:
        from_attributes = True