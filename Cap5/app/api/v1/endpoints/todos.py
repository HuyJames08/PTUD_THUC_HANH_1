from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.todo import Todo, TodoCreate, TodoUpdatePartial
from app.repositories.todo_repo import todo_repo
from app.db.session import get_db
from app.models.user import User
from app.api.deps import get_current_user # Import người gác cổng

router = APIRouter()

@router.get("/", response_model=List[Todo])
def read_todos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_repo.get_all_by_owner(db, owner_id=current_user.id, skip=skip, limit=limit)

@router.post("/", response_model=Todo)
def create_todo(todo_in: TodoCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_repo.create_with_owner(db, obj_in=todo_in, owner_id=current_user.id)

@router.get("/{todo_id}", response_model=Todo)
def read_todo(todo_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_todo = todo_repo.get_by_id_and_owner(db, todo_id=todo_id, owner_id=current_user.id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Không tìm thấy hoặc bạn không có quyền!")
    return db_todo

@router.patch("/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_in: TodoUpdatePartial, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_todo = todo_repo.get_by_id_and_owner(db, todo_id=todo_id, owner_id=current_user.id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Không tìm thấy!")
    
    update_data = todo_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_todo, key, value)
    
    db.commit()
    db.refresh(db_todo)
    return db_todo

@router.post("/{todo_id}/complete", response_model=Todo)
def complete_todo(todo_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_todo = todo_repo.get_by_id_and_owner(db, todo_id=todo_id, owner_id=current_user.id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Không tìm thấy!")
    
    db_todo.is_done = True
    db.commit()
    db.refresh(db_todo)
    return db_todo