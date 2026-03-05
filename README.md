# 🚀 Bài 05 - Bài tập To-Do List (FastAPI)

Dự án quản lý công việc (To-Do List) được xây dựng bằng **FastAPI**, phát triển lộ trình từ cơ bản đến nâng cao (Cấp 0 - Cấp 8) nhằm nắm vững kiến trúc Backend.

## 👨‍🎓 Thông tin sinh viên
* **Họ và tên:** Lê Đức Hòa
* **MSSV:** 23632141
* **Lớp:** DHKHDL19A

---

## 📈 Mô tả và Kết quả đạt được qua từng cấp độ

### 🔹 Cấp 0: Khởi tạo FastAPI cơ bản
Thiết lập thành công ứng dụng FastAPI tối thiểu với các endpoint kiểm tra trạng thái (`/health` và `/`).
<p>
  <img width="438" alt="image" src="https://github.com/user-attachments/assets/533ae0bc-230d-4c24-be13-70b17010ddc3" />
  <img width="452" alt="image" src="https://github.com/user-attachments/assets/75b18c78-4a80-49fd-b2b5-d0870d2878f7" />
</p>

### 🔹 Cấp 1: CRUD cơ bản (In-Memory)
Khởi tạo FastAPI và thực hiện các thao tác Thêm, Đọc, Sửa, Xóa (CRUD) cơ bản lưu trữ trong RAM.
* **1. Tạo To-Do-List:**<br>
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/f1d610cc-9e9e-4112-af42-5c7687e0c5a9" />
* **2. Xem To-Do-List vừa tạo:**<br>
  <img width="418" alt="image" src="https://github.com/user-attachments/assets/f29423a6-2e35-4040-b746-eee889075bc1" />
* **3. Cập nhật dữ liệu:**<br>
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/23d56ac7-ac59-48a5-ab96-8173e93f9fd4" />
  <img width="427" alt="image" src="https://github.com/user-attachments/assets/07e28cc1-9b1c-4acb-a493-1e85a9e17a28" />
* **4. Xóa dữ liệu:**<br>
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/3ec96c40-9e51-479f-88d2-55f68c245ab2" />
  <img width="434" alt="image" src="https://github.com/user-attachments/assets/6dddbeab-05ba-4a8a-b405-da07c2f56c21" />

### 🔹 Cấp 2: Validation dữ liệu & Pagination
Kiểm soát dữ liệu đầu vào chuyên sâu, hỗ trợ Lọc (Filter `is_done`), Tìm kiếm (Search `q`), Sắp xếp (Sort) và Phân trang (Pagination).
* **Dữ liệu ban đầu:**<br>
  <img width="463" alt="image" src="https://github.com/user-attachments/assets/92ef7aa9-95e5-481e-b3b3-79b5a50d3d8e" />
* **Filter & Search:**<br>
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/a3e0fe56-44c1-4d33-9a0e-a0cf66f78777" />
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/201c4242-2130-4875-a1fc-b970401425b6" />
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/2029e287-20e6-4c2f-8956-e248c7597b13" />

### 🔹 Cấp 3: Tách tầng logic
Tái cấu trúc mã nguồn theo chuẩn Layered Architecture (Router -> Service -> Repository) giúp code sạch và dễ bảo trì.

### 🔹 Cấp 4: Database & ORM
Tích hợp **SQLAlchemy ORM** và **Alembic** để quản lý Cơ sở dữ liệu (SQLite).
<p>
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/c28673a3-f2cd-4cc6-bb30-ec0e7fe62f73" />
  <img width="500" alt="image" src="https://github.com/user-attachments/assets/f080e578-39a7-4965-ad0e-b06832e19518" />
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/23a38a7c-0985-4666-9a3f-07c3682464ae" />
</p>

### 🔹 Cấp 5: Bảo mật & Phân quyền Người dùng (User)
* Hệ thống Authentication sử dụng **JWT (JSON Web Token)**.
* Mã hóa (Hash) mật khẩu bằng **Bcrypt**.
* Phân quyền dữ liệu chặt chẽ: Người dùng chỉ có thể quản lý To-do của chính mình.
<p>
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/76fd8795-485e-4028-be3e-eabcf01f5f98" />
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/a0942a12-8512-43f7-bd59-4f6c9bb08483" />
  <img width="657" alt="image" src="https://github.com/user-attachments/assets/e1794f42-6d65-4d83-a5c4-2e5d76c52a0c" />
  <img width="643" alt="image" src="https://github.com/user-attachments/assets/47e0917f-d7be-450f-9a4c-696ca0a72388" />
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/5e236cfc-8150-4331-801b-b3a9f58329ff" />
  <img width="800" alt="image" src="https://github.com/user-attachments/assets/331a3662-7e5d-4b76-a6b9-b654da5ffc83" />
</p>

### 🔹 Cấp 6: Tính năng mở rộng
* Bổ sung thuộc tính Quản lý **Deadline** (`due_date`) và **Tags**.
* Cung cấp API lọc nhanh: Công việc hôm nay, Công việc quá hạn.

### 🔹 Cấp 7: Kiểm thử & Triển khai
* Bao phủ hệ thống bằng Unit Test tự động với **Pytest**.
* Sẵn sàng đóng gói và triển khai ứng dụng bằng **Docker** và **Docker Compose**.

### 🔹 Cấp 8: Tính năng nâng cao
* **Soft Delete:** Triển khai tính năng xóa mềm dữ liệu (sử dụng trường `deleted_at`) giúp khôi phục dữ liệu khi cần thiết thay vì xóa vĩnh viễn khỏi DB.

---

## 🛠 Hướng dẫn cài đặt và chạy dự án

**Bước 1: Clone dự án về máy**
```bash
git clone [https://github.com/phoret17/LeDucHoa_PTUD_TH1.git](https://github.com/phoret17/LeDucHoa_PTUD_TH1.git)
cd LeDucHoa_PTUD_TH1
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
**Bước 3: Cài đặt các thư viện cần thiết**
```bash
pip install -r requirements.txt
```
**Bước 4: Thiết lập biến môi trường**
Tạo một file có tên là `.env` ở thư mục gốc của dự án (ngang hàng với file `main.py`) và thêm nội dung sau:
```bash
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=chuoi_ky_tu_bi_mat_cua_ban_tu_tao
ACCESS_TOKEN_EXPIRE_MINUTES=60
```
**Bước 5: Khởi tạo Cơ sở dữ liệu (Migration)**
```bash
alembic upgrade head
```
**Bước 7: Di chuyển đến thư mục cần xem**
```bash
cd Cap0 (Bạn có thể thay bằng cấp khác)
```
**Bước 6: Khởi chạy Server Backend**
- Nếu Cap0:
```bash
uvicorn main:app --reload
```
- Nếu Cap4, Cap5, Cap6, Cap7:
```bash
uvicorn app.main:app --reload
```
Tài liệu API (Swagger UI): Truy cập `http://127.0.0.1:8000/docs` để test API trực tiếp.

Giao diện Web: Mở trực tiếp file `frontend/index.html` trên trình duyệt để sử dụng ứng dụng.
