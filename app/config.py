from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "API Service Template"
    DATABASE_URL: str = "sqlite:///./data/app.db"
    API_KEY: str = "changeme"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
