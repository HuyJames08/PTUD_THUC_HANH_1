from sqlalchemy.orm import Session
from app.models.todo import Todo
from app.schemas.todo import TodoCreate

class TodoRepository:
    def get_all(self, db: Session, skip: int = 0, limit: int = 10):
        return db.query(Todo).offset(skip).limit(limit).all()

    def get_by_id(self, db: Session, todo_id: int):
        return db.query(Todo).filter(Todo.id == todo_id).first()

    def create(self, db: Session, obj_in: TodoCreate):
        db_obj = Todo(
            title=obj_in.title,
            description=obj_in.description,
            is_done=obj_in.is_done
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

todo_repo = TodoRepository()