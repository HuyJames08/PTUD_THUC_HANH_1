from pydantic import BaseModel, EmailStr, field_serializer
from datetime import datetime
from pydantic import ConfigDict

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

    model_config = ConfigDict(from_attributes = True)