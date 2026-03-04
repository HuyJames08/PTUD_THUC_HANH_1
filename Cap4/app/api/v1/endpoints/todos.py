from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.todo import Todo, TodoCreate, TodoUpdatePartial
from app.repositories.todo_repo import todo_repo
from app.db.session import get_db

router = APIRouter()

@router.get("/", response_model=List[Todo])
def read_todos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return todo_repo.get_all(db, skip=skip, limit=limit)

@router.post("/", response_model=Todo)
def create_todo(todo_in: TodoCreate, db: Session = Depends(get_db)):
    return todo_repo.create(db, obj_in=todo_in)

@router.patch("/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_in: TodoUpdatePartial, db: Session = Depends(get_db)):
    db_todo = todo_repo.get_by_id(db, todo_id=todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Không tìm thấy!")
    
    update_data = todo_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_todo, key, value)
    
    db.commit()
    db.refresh(db_todo)
    return db_todo

@router.post("/{todo_id}/complete", response_model=Todo)
def complete_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = todo_repo.get_by_id(db, todo_id=todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Không tìm thấy!")
    
    db_todo.is_done = True
    db.commit()
    db.refresh(db_todo)
    return db_todo