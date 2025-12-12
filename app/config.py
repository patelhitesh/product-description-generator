from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OLLAMA_API_URL: str
    OLLAMA_API_KEY: str
    MODEL_NAME: str

    class Config:
        env_file = ".env"

settings = Settings()
