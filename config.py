from pydantic_settings import BaseSettings,SettingsConfigDict
import os



class Settings(BaseSettings):
    CMC_API_KEY: str
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()