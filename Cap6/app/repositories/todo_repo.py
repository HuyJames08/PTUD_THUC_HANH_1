from sqlalchemy.orm import Session
from app.models.todo import Todo, vn_now # Import hàm vn_now từ model
from app.schemas.todo import TodoCreate
from datetime import timedelta

class TodoRepository:
    def get_all_by_owner(self, db: Session, owner_id: int, skip: int = 0, limit: int = 10):
        return db.query(Todo).filter(Todo.owner_id == owner_id).offset(skip).limit(limit).all()

    def get_by_id_and_owner(self, db: Session, todo_id: int, owner_id: int):
        return db.query(Todo).filter(Todo.id == todo_id, Todo.owner_id == owner_id).first()

    def create_with_owner(self, db: Session, obj_in: TodoCreate, owner_id: int):
        db_obj = Todo(
            title=obj_in.title,
            description=obj_in.description,
            is_done=obj_in.is_done,
            due_date=obj_in.due_date, # Nhận due_date
            tags=obj_in.tags,         # Nhận tags
            owner_id=owner_id
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    # --- 2 HÀM MỚI CHO CẤP 6 ---
    def get_today(self, db: Session, owner_id: int):
        now = vn_now()
        # Lấy mốc 00:00:00 của ngày hôm nay
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        # Lấy mốc 00:00:00 của ngày mai
        end_of_day = start_of_day + timedelta(days=1)
        
        # Tìm các công việc có deadline rơi vào trong khoảng hôm nay
        return db.query(Todo).filter(
            Todo.owner_id == owner_id,
            Todo.due_date >= start_of_day,
            Todo.due_date < end_of_day
        ).all()

    def get_overdue(self, db: Session, owner_id: int):
        now = vn_now()
        # Tìm công việc chưa làm (is_done == False) VÀ deadline nhỏ hơn giờ hiện tại
        return db.query(Todo).filter(
            Todo.owner_id == owner_id,
            Todo.is_done == False,
            Todo.due_date < now
        ).all()

todo_repo = TodoRepository()