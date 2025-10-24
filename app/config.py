from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./task_tracker_db" 
    APP_NAME: str = "Task Tracker API"
    DEBUG: bool = True

class Config:
    env_file = ".env"

settings = Settings()