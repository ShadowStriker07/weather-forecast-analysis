import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "WeatherApp API"
    ENV: str = "development"
    PORT: int = 8000
    MONGODB_URI: str
    MONGODB_DB: str = "weatherapp"
    OPENWEATHER_API_KEY: str
    YOUTUBE_API_KEY: str = ""
    GOOGLE_MAPS_EMBED_API_KEY: str = ""
    CORS_ORIGINS: str = "[localhost](http://localhost:5173)"

    class Config:
        env_file = ".env"

settings = Settings()
