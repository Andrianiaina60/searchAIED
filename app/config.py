from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    openai_api_key: str             # ← toujours required, mais on peut forcer une fallback
    chroma_path: str = "./data/chroma_db"
    collection_name: str = "education_content"

    model_config = SettingsConfigDict(
        env_file=".env",              # ← assure-toi que c'est bien là
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",               # ← tolère les variables en plus dans .env
    )


settings = Settings()