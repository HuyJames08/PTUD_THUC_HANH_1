from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# --- THÊM ĐOẠN NÀY ĐỂ CHO PHÉP WEB GỌI API ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Cho phép mọi trang Web gọi vào
    allow_credentials=True,
    allow_methods=["*"], # Cho phép mọi lệnh GET, POST, PUT, DELETE
    allow_headers=["*"], # Cho phép mọi Header (bao gồm cả Header chứa Token)
)
# ---------------------------------------------

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def root():
    return {"message": "Hệ thống FastAPI To-Do đã sẵn sàng!"}