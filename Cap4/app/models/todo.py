from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime, timezone, timedelta
from app.db.session import Base

# Tạo múi giờ Việt Nam (UTC + 7 tiếng)
VN_TZ = timezone(timedelta(hours=7))

# Hàm lấy giờ Việt Nam hiện tại
def vn_now():
    return datetime.now(VN_TZ)

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String, nullable=True)
    is_done = Column(Boolean, default=False)
    
    # Sử dụng 'default' và 'onupdate' gọi hàm vn_now (không có dấu ngoặc tròn)
    created_at = Column(DateTime(timezone=True), default=vn_now)
    updated_at = Column(DateTime(timezone=True), default=vn_now, onupdate=vn_now)