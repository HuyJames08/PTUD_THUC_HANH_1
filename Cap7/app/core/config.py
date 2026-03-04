from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI To-Do Pro (Level 5)"
    # Đổi tên file DB tại đây để dự phòng nếu file .env bị lỗi:
    DATABASE_URL: str = "sqlite:///./cap7_app.db"
    API_V1_STR: str = "/api/v1"
    
    SECRET_KEY: str = "secret" 
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()