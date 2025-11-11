from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DB_URL: str = Field("postgres+asyncpg://user_fastapi:password_fastapi@localhost/db_fastapi")

settings = Settings()