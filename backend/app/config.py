from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    mongodb_uri: str = "mongodb://localhost:27017"
    db_name: str = "vivapilot"
    gemini_api_key: str = ""
    whisper_model: str = "base"

    class Config:
        env_file = ".env"

settings = Settings()