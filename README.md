# Bài 05 - Bài tập to-do-list

Dự án quản lý công việc (To-Do List) được xây dựng bằng **FastAPI** được phát triển từ cơ bản đến nâng cao (Cấp 0 - Cấp 8).

## Thông tin sinh viên
- **Họ và tên:** Lê Đức Hòa
- **MSSV:** 23632141
- **Lớp:** DHKHDL19A

### Mô tả và kết quả  đạt được ở từng cấp độ:
- **Cấp 0:** Khởi tạo được FastAPI cơ bản.
<img width="438" height="216" alt="image" src="https://github.com/user-attachments/assets/533ae0bc-230d-4c24-be13-70b17010ddc3" />
<br>
<img width="452" height="204" alt="image" src="https://github.com/user-attachments/assets/75b18c78-4a80-49fd-b2b5-d0870d2878f7" />

  
- **Cấp 1:** Khởi tạo FastAPI và CRUD cơ bản lưu trữ trong RAM.
  - Tạo To-Do-List
<img width="1915" height="868" alt="image" src="https://github.com/user-attachments/assets/f1d610cc-9e9e-4112-af42-5c7687e0c5a9" />
<br>
  - Xem 
  
- **Cấp 2:** Validation dữ liệu chuyên sâu, hỗ trợ Filter (is_done), Search (q), Sort và Pagination.
  
- **Cấp 3:** Tách tầng logic (Router -> Service -> Repository) giúp code sạch và dễ bảo trì.
  
- **Cấp 4:** Tích hợp **SQLAlchemy ORM** và **Alembic** để quản lý Database (SQLite).

- **Cấp 5:** Bảo mật và Người dùng (User)
  - Hệ thống Authentication dùng **JWT (JSON Web Token)**.
  - Hash mật khẩu bằng **Bcrypt**.
  - Phân quyền dữ liệu: Người dùng chỉ có thể quản lý To-do của chính mình.

- **Cấp 6:** Thêm các tính năng nâng cao như Quản lý **Deadline** (`due_date`) và **Tags**.
  - API lọc nhanh: Công việc hôm nay, công việc quá hạn.

- **Cấp 7:** Kiểm thử và Triển khai (Cấp 7)
  - Hệ thống Unit Test tự động bằng **Pytest**.
  - Đóng gói ứng dụng bằng **Docker** và **Docker Compose** (nếu dùng **Postgres**)

- **Cấp 8:** Thêm một số tính năng.
  - - **Soft Delete:** Xóa mềm dữ liệu (sử dụng trường `deleted_at`) giúp khôi phục dữ liệu khi cần..
   
## 🛠 Hướng dẫn cài đặt và chạy dự án

Dự án này có thể được khởi chạy theo 2 cách: chạy trực tiếp trên máy (Local) hoặc thông qua Docker.

### 1. Chạy trên môi trường Local (Máy cá nhân)

**Bước 1: Clone dự án về máy**
```bash
git clone [https://github.com/phoret17/LeDucHoa_PTUD_TH1.git](https://github.com/phoret17/LeDucHoa_PTUD_TH1.git)
cd LeDucHoa_PTUD_TH1
```
**Bước 2: Tạo và kích hoạt môi trường ảo (Virtual Environment)**

# Đối với Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

# Đối với macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```
