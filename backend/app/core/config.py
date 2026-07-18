from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Community Intelligence Platform API"
    API_V1_STR: str = "/api/v1"
    
    # Supabase PostgreSQL connection string
    SQLALCHEMY_DATABASE_URI: str = "postgresql://user:password@localhost/db"
    
    # JWT Config
    SECRET_KEY: str = "supersecretkey_please_change_in_production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()
