import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database
    database_url: str = "postgresql://postgres:password@localhost:5432/stock_predictor"
    
    # Market Data API
    alpha_vantage_api_key: str = ""
    polygon_api_key: str = ""
    finnhub_api_key: str = ""
    
    # ML settings
    ml_data_dir: str = "./data"
    model_save_dir: str = "./models"
    
    # Feature engineering
    lookback_days: int = 60
    
    class Config:
        env_file = ".env"
        protected_namespaces = ()  # Allow fields starting with 'model_'


settings = Settings()

# Create directories if they don't exist
os.makedirs(settings.ml_data_dir, exist_ok=True)
os.makedirs(settings.model_save_dir, exist_ok=True)
