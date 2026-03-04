from sqlalchemy.orm import Session
from app.models.todo import Todo
from app.schemas.todo import TodoCreate

class TodoRepository:
    # Lấy Todo theo owner_id
    def get_all_by_owner(self, db: Session, owner_id: int, skip: int = 0, limit: int = 10):
        return db.query(Todo).filter(Todo.owner_id == owner_id).offset(skip).limit(limit).all()

    # Lấy chi tiết phải khớp owner_id
    def get_by_id_and_owner(self, db: Session, todo_id: int, owner_id: int):
        return db.query(Todo).filter(Todo.id == todo_id, Todo.owner_id == owner_id).first()

    # Tạo Todo gắn với owner_id
    def create_with_owner(self, db: Session, obj_in: TodoCreate, owner_id: int):
        db_obj = Todo(
            title=obj_in.title,
            description=obj_in.description,
            is_done=obj_in.is_done,
            owner_id=owner_id
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

todo_repo = TodoRepository()