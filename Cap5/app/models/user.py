from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone, timedelta
from app.db.session import Base

VN_TZ = timezone(timedelta(hours=7))
def vn_now(): return datetime.now(VN_TZ)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean(), default=True)
    created_at = Column(DateTime(timezone=True), default=vn_now)

    todos = relationship("Todo", back_populates="owner")