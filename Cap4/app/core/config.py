from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI To-Do Pro"
    DATABASE_URL: str = "sqlite:///./cap4_app.db"
    API_V1_STR: str = "/api/v1"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()