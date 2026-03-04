from fastapi.testclient import TestClient
from app.main import app
from app.api.deps import get_current_user
from app.models.user import User

# Trở lại cách khai báo nguyên bản, đơn giản nhất của FastAPI
client = TestClient(app)

def override_get_current_user():
    return User(id=1, email="test_user@example.com", is_active=True)

app.dependency_overrides[get_current_user] = override_get_current_user

def test_create_todo_success():
    response = client.post(
        "/api/v1/todos/",
        json={"title": "Viết Unit Test", "description": "Dùng pytest", "tags": ["test"]}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Viết Unit Test"
    print("\n✅ [PASS] Chức năng TẠO To-do hoạt động hoàn hảo!")

def test_create_todo_validation_fail():
    response = client.post("/api/v1/todos/", json={"title": "A"})
    assert response.status_code == 422
    print("\n✅ [PASS] Chức năng BẮT LỖI nhập liệu (Validation) hoạt động đúng!")

def test_read_todo_not_found():
    response = client.get("/api/v1/todos/999999")
    assert response.status_code == 404
    print("\n✅ [PASS] Chức năng BÁO LỖI 404 (Không tìm thấy) hoạt động chuẩn xác!")

def test_auth_fail():
    app.dependency_overrides.pop(get_current_user, None)
    response = client.get("/api/v1/todos/")
    assert response.status_code == 401
    print("\n✅ [PASS] Chức năng BẢO MẬT (Chặn người lạ) cực kỳ an toàn!")