from pydantic import BaseModel, Field, field_serializer
from typing import Optional, List
from datetime import datetime

class TodoBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = None
    is_done: bool = False
    # --- THÊM 2 TRƯỜNG NÀY ---
    due_date: Optional[datetime] = None
    tags: List[str] = [] # Mặc định là mảng rỗng nếu không nhập

class TodoCreate(TodoBase):
    pass

class TodoUpdatePartial(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = None
    is_done: Optional[bool] = None
    due_date: Optional[datetime] = None
    tags: Optional[List[str]] = None

class Todo(TodoBase):
    id: int
    owner_id: int 
    created_at: datetime
    updated_at: datetime

    # Cập nhật serializer để format cả due_date, và bỏ qua nếu nó là None
    @field_serializer('created_at', 'updated_at', 'due_date')
    def serialize_datetime(self, dt: Optional[datetime], _info):
        if dt is None:
            return None
        return dt.strftime("%H:%M:%S %d/%m/%Y")

    class Config:
        from_attributes = True