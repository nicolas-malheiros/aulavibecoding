from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./tasks.sqlite"
    APP_NAME: str = "Task Management API"
    DEBUG: bool = True

    class Config:
        env_file = ".env"

settings = Settings()
