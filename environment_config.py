from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    OPENAI_DEFAULT_MODEL: str = "us.anthropic.claude-opus-4-6-v1"
    OPENAI_DEFAULT_EMBEDDING_MODEL: str = "text-embedding-3-large"
    AI_API_BASE_URL: str = ""
    AI_API_KEY: str = ""

    model_config=SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
