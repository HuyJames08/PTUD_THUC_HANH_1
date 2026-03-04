from pydantic import BaseModel, Field, field_serializer
from typing import Optional
from datetime import datetime

class TodoBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = None
    is_done: bool = False

class TodoCreate(TodoBase):
    pass

class TodoUpdatePartial(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = None
    is_done: Optional[bool] = None

class Todo(TodoBase):
    id: int
    owner_id: int # Thêm trường này để trả về biết của ai
    created_at: datetime
    updated_at: datetime

    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, dt: datetime, _info):
        return dt.strftime("%H:%M:%S %d/%m/%Y")

    class Config:
        from_attributes = True