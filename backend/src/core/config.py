from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "AI Resume Screening System"
    ENV: str = "development"

    DATABASE_URL: str

    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()
