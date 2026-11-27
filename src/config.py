"""Environment & model configuration."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    google_api_key: str
    llm_model: str = "gemini-3.5-flash-lite"
    embedding_model: str = "gemini-embedding-001"
    chroma_persist_dir: str = "./chroma_db"
    chroma_dir: str = "./chroma_db"
    data_dir: str = "./data/sample_docs"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()