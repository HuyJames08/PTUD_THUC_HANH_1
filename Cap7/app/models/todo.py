from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime, timezone, timedelta
from app.db.session import Base

VN_TZ = timezone(timedelta(hours=7))
def vn_now(): return datetime.now(VN_TZ)

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String, nullable=True)
    is_done = Column(Boolean, default=False)
    
    # --- 2 CỘT MỚI CHO CẤP 6 ---
    due_date = Column(DateTime(timezone=True), nullable=True) # Có thể null nếu việc không có deadline
    tags = Column(JSON, default=list) # Lưu thẳng mảng ["work", "urgent"] vào DB
    # ---------------------------

    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="todos")

    created_at = Column(DateTime(timezone=True), default=vn_now)
    updated_at = Column(DateTime(timezone=True), default=vn_now, onupdate=vn_now)