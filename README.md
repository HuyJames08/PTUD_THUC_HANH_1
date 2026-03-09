#  Bài 05 - To-Do List API (FastAPI)

Dự án **To-Do List Backend** được xây dựng bằng **FastAPI**, phát triển theo lộ trình từ **Cấp 0 → Cấp 8** nhằm nắm vững kiến trúc Backend hiện đại.

Các công nghệ sử dụng trong dự án:

* FastAPI
* SQLAlchemy ORM
* Alembic Migration
* JWT Authentication
* Bcrypt Password Hashing
* Pytest Testing
* Docker & Docker Compose

---

#  Thông tin sinh viên

| Thông tin |                |
| --------- | -------------- |
| Họ và tên | **Nguyễn Minh Huy** |
| MSSV      | **23635041**   |
| Lớp       | **DHKHDL19A**  |

---

#  Kết quả đạt được qua từng cấp độ

---

# 🔹 Cấp 0: Khởi tạo FastAPI cơ bản

Thiết lập ứng dụng FastAPI cơ bản với các endpoint kiểm tra trạng thái.

### Endpoint

```
GET /
GET /health
```


<p>

<img src="https://github.com/user-attachments/assets/533ae0bc-230d-4c24-be13-70b17010ddc3" width="420">

<br>

<sub>Hình 1: Endpoint kiểm tra trạng thái API</sub>

<br><br>

<img src="https://github.com/user-attachments/assets/75b18c78-4a80-49fd-b2b5-d0870d2878f7" width="420">

<br>

<sub>Hình 2: API hoạt động thành công trên Swagger</sub>

</p>

---

# 🔹 Cấp 1: CRUD cơ bản (In-Memory)

Triển khai các thao tác **CRUD cơ bản** lưu trữ dữ liệu trong RAM.

### 1. Tạo To-Do

<img src="https://github.com/user-attachments/assets/f1d610cc-9e9e-4112-af42-5c7687e0c5a9" width="800">

<p align="center"><sub>Hình 3: Tạo một công việc mới</sub></p>

---

### 2. Xem danh sách To-Do

<img src="https://github.com/user-attachments/assets/f29423a6-2e35-4040-b746-eee889075bc1" width="500">

<p align="center"><sub>Hình 4: Danh sách công việc sau khi tạo</sub></p>

---

### 3. Cập nhật dữ liệu

<img src="https://github.com/user-attachments/assets/23d56ac7-ac59-48a5-ab96-8173e93f9fd4" width="800">

<br>

<img src="https://github.com/user-attachments/assets/07e28cc1-9b1c-4acb-a493-1e85a9e17a28" width="500">

<p align="center"><sub>Hình 5: Cập nhật trạng thái công việc</sub></p>

---

### 4. Xóa dữ liệu

<img src="https://github.com/user-attachments/assets/3ec96c40-9e51-479f-88d2-55f68c245ab2" width="800">

<br>

<img src="https://github.com/user-attachments/assets/6dddbeab-05ba-4a8a-b405-da07c2f56c21" width="500">

<p align="center"><sub>Hình 6: Xóa công việc khỏi hệ thống</sub></p>

---

# 🔹 Cấp 2: Validation dữ liệu & Pagination

Hệ thống hỗ trợ:

* Validation dữ liệu đầu vào
* Filter theo trạng thái (`is_done`)
* Search theo từ khóa (`q`)
* Sort dữ liệu
* Pagination

### Dữ liệu ban đầu

<img src="https://github.com/user-attachments/assets/92ef7aa9-95e5-481e-b3b3-79b5a50d3d8e" width="500">

<p align="center"><sub>Hình 7: Dữ liệu ban đầu</sub></p>

---

### Filter & Search

<img src="https://github.com/user-attachments/assets/a3e0fe56-44c1-4d33-9a0e-a0cf66f78777" width="800">

<img src="https://github.com/user-attachments/assets/201c4242-2130-4875-a1fc-b970401425b6" width="800">

<img src="https://github.com/user-attachments/assets/2029e287-20e6-4c2f-8956-e248c7597b13" width="800">

<p align="center"><sub>Hình 8: Chức năng lọc và tìm kiếm dữ liệu</sub></p>

---

# 🔹 Cấp 3: Tách tầng logic

Tái cấu trúc hệ thống theo **Layered Architecture**

```
Router
   ↓
Service
   ↓
Repository
   ↓
Database
```

Lợi ích:

* Code dễ bảo trì
* Dễ mở rộng
* Dễ viết Unit Test

---

# 🔹 Cấp 4: Database & ORM

Tích hợp:

* **SQLAlchemy ORM**
* **Alembic Migration**
* **SQLite Database**

<img src="https://github.com/user-attachments/assets/c28673a3-f2cd-4cc6-bb30-ec0e7fe62f73" width="800">

<img src="https://github.com/user-attachments/assets/f080e578-39a7-4965-ad0e-b06832e19518" width="500">

<img src="https://github.com/user-attachments/assets/23a38a7c-0985-4666-9a3f-07c3682464ae" width="800">

<p align="center"><sub>Hình 9: Kết nối và quản lý dữ liệu bằng ORM</sub></p>

---

# 🔹 Cấp 5: Authentication & Authorization

Triển khai hệ thống xác thực người dùng:

* JWT Authentication
* Bcrypt Password Hashing
* Phân quyền dữ liệu theo người dùng

### Đăng ký tài khoản

<img src="https://github.com/user-attachments/assets/76fd8795-485e-4028-be3e-eabcf01f5f98" width="800">

<p align="center"><sub>Hình 10: Đăng ký tài khoản</sub></p>

---

### Đăng nhập

<img src="https://github.com/user-attachments/assets/a0942a12-8512-43f7-bd59-4f6c9bb08483" width="800">

<img src="https://github.com/user-attachments/assets/e1794f42-6d65-4d83-a5c4-2e5d76c52a0c" width="650">

<p align="center"><sub>Hình 11: Đăng nhập và nhận JWT Token</sub></p>

---

# 🔹 Cấp 6: Tính năng mở rộng

Bổ sung các thuộc tính:

* `due_date` – Deadline công việc
* `tags` – Phân loại công việc

API hỗ trợ:

```
GET /todos/today
GET /todos/overdue
```

---

# 🔹 Cấp 7: Kiểm thử & Triển khai

Hệ thống được kiểm thử bằng:

* **Pytest**

Chuẩn bị triển khai bằng:

* **Docker**
* **Docker Compose**

<img src="https://github.com/user-attachments/assets/6001cef2-161d-4184-99b8-82571798b50f">

<p align="center"><sub>Hình 12: Kết quả chạy test hệ thống</sub></p>

---

# 🔹 Cấp 8: Soft Delete

Triển khai tính năng **xóa mềm dữ liệu**

```
deleted_at = timestamp
```

Lợi ích:

* Không mất dữ liệu
* Có thể khôi phục
* Hỗ trợ audit dữ liệu

---

# 🛠 Hướng dẫn cài đặt và chạy dự án

## 1. Clone dự án

```
git clone https://github.com/phoret17/LeDucHoa_PTUD_TH1.git
cd LeDucHoa_PTUD_TH1
```

---

## 2. Tạo Virtual Environment

### Windows

```
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Cài đặt thư viện

```
pip install -r requirements.txt
```

---

## 4. Tạo file `.env`

```
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=your_secret_key
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

## 5. Migration Database

```
alembic upgrade head
```

---

## 6. Chạy Server

Nếu chạy **Cap0**

```
uvicorn main:app --reload
```

Nếu chạy **Cap4 → Cap8**

```
uvicorn app.main:app --reload
```

---

#  Tài liệu API

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# 🌐 Giao diện Web

Mở file:

```
frontend/index.html
```

trực tiếp trên trình duyệt để sử dụng ứng dụng.
