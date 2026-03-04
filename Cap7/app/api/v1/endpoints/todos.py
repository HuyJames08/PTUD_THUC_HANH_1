from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.todo import Todo, TodoCreate, TodoUpdatePartial
from app.repositories.todo_repo import todo_repo
from app.db.session import get_db
from app.models.user import User
from app.api.deps import get_current_user

router = APIRouter()

@router.get(
    "/", 
    response_model=List[Todo],
    summary="Lấy danh sách toàn bộ công việc",
    description="Trả về danh sách tất cả các To-do thuộc về người dùng đang đăng nhập. Có hỗ trợ phân trang thông qua `skip` và `limit`."
)
def read_todos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_repo.get_all_by_owner(db, owner_id=current_user.id, skip=skip, limit=limit)

@router.post(
    "/", 
    response_model=Todo,
    summary="Tạo một công việc mới",
    description="Tạo một To-do mới và tự động gắn vào tài khoản của bạn. Bạn có thể truyền thêm **deadline** (`due_date`) và **nhãn** (`tags`) để quản lý công việc tốt hơn."
)
def create_todo(todo_in: TodoCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_repo.create_with_owner(db, obj_in=todo_in, owner_id=current_user.id)

# --- CÁC API LỌC ĐẶC BIỆT ---
@router.get(
    "/today", 
    response_model=List[Todo],
    summary="📌 Lấy công việc hôm nay",
    description="Lọc và trả về danh sách các công việc có hạn chót (`due_date`) rơi vào **ngày hôm nay**."
)
def read_todos_today(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_repo.get_today(db, owner_id=current_user.id)

@router.get(
    "/overdue", 
    response_model=List[Todo],
    summary="⚠️ Lấy công việc quá hạn",
    description="Tìm các công việc **chưa hoàn thành** (`is_done` = False) và đã **vượt qua thời gian hạn chót** (`due_date` nhỏ hơn hiện tại)."
)
def read_todos_overdue(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_repo.get_overdue(db, owner_id=current_user.id)
# ----------------------------------------------

@router.get(
    "/{todo_id}", 
    response_model=Todo,
    summary="Xem chi tiết một công việc",
    description="Lấy thông tin chi tiết của một công việc cụ thể dựa vào `todo_id`. Hệ thống sẽ kiểm tra xem bạn có phải là chủ nhân của công việc này hay không."
)
def read_todo(todo_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_todo = todo_repo.get_by_id_and_owner(db, todo_id=todo_id, owner_id=current_user.id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Không tìm thấy hoặc bạn không có quyền!")
    return db_todo

@router.patch(
    "/{todo_id}", 
    response_model=Todo,
    summary="Cập nhật thông tin công việc",
    description="Sửa một phần thông tin của công việc. Bạn chỉ cần gửi lên các trường cần sửa (ví dụ: chỉ gửi `title` hoặc `tags`), các trường khác sẽ được giữ nguyên."
)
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

@router.post(
    "/{todo_id}/complete", 
    response_model=Todo,
    summary="✅ Đánh dấu hoàn thành nhanh",
    description="Một API tiện lợi (Shortcut) để chuyển trạng thái `is_done` của công việc thành **True** chỉ với một cú click chuột."
)
def complete_todo(todo_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_todo = todo_repo.get_by_id_and_owner(db, todo_id=todo_id, owner_id=current_user.id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Không tìm thấy!")
    
    db_todo.is_done = True
    db.commit()
    db.refresh(db_todo)
    return db_todo