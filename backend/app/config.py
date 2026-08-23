import os

class Config:
    """Configuration settings for the backend application."""
    
    # Database configuration
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///default.db")
    
    # API keys and secrets
    API_KEY = os.getenv("API_KEY", "your_api_key_here")
    
    # Other configurations
    DEBUG = os.getenv("DEBUG", "False") == "True"
    MAINTENANCE_BLOCK_DURATION = int(os.getenv("MAINTENANCE_BLOCK_DURATION", 60))  # in minutes
    MAX_CONCURRENT_BLOCKS = int(os.getenv("MAX_CONCURRENT_BLOCKS", 5))  # maximum number of concurrent maintenance blocks

    # Logging configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")