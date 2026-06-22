from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    project_name: str = "agentic-insight-pipeline"

    kafka_bootstrap_servers: str = "localhost:9094"
    kafka_raw_topic: str = "raw.events"
    kafka_clean_topic: str = "clean.events"
    kafka_insights_topic: str = "analyzed.insights"

    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "corporate_insights"

    n8n_webhook_url: str = "http://localhost:5678/webhook/corporate-insight-alerts"

    openai_api_key: str = ""
    llm_model: str = "gpt-4o-mini"
    embedding_model: str = "text-embedding-3-small"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
