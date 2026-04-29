import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

class Config:
    """Base configuration"""
    PROJECT_NAME = os.getenv("PROJECT_NAME", "CyberShield Network")
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    DEBUG = os.getenv("DEBUG", "true").lower() == "true"
    
    # Backend
    BACKEND_HOST = os.getenv("BACKEND_HOST", "0.0.0.0")
    BACKEND_PORT = int(os.getenv("BACKEND_PORT", 5000))
    BACKEND_LOG_LEVEL = os.getenv("BACKEND_LOG_LEVEL", "INFO")
    
    # Paths
    MODEL_PATH = os.getenv("MODEL_PATH", "./backend/models")
    DATA_PATH = os.getenv("DATA_PATH", "./backend/data")
    LOG_DIR = os.getenv("LOG_DIR", "./logs")
    LOG_FILE = os.getenv("LOG_FILE", "cybershield.log")
    
    # ML Configuration
    DEVICE = os.getenv("DEVICE", "cpu")
    BATCH_SIZE = int(os.getenv("BATCH_SIZE", 32))
    LEARNING_RATE = float(os.getenv("LEARNING_RATE", 0.001))
    EPOCHS = int(os.getenv("EPOCHS", 50))
    RANDOM_SEED = int(os.getenv("RANDOM_SEED", 42))
    
    # Threat Detection Thresholds
    RANSOMWARE_THRESHOLD = float(os.getenv("RANSOMWARE_THRESHOLD", 0.7))
    PHISHING_THRESHOLD = float(os.getenv("PHISHING_THRESHOLD", 0.75))
    DEEPFAKE_THRESHOLD = float(os.getenv("DEEPFAKE_THRESHOLD", 0.8))
    ANOMALY_THRESHOLD = float(os.getenv("ANOMALY_THRESHOLD", 0.65))
    
    # Security
    JWT_SECRET = os.getenv("JWT_SECRET", "your_jwt_secret_key_here")
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:8501").split(",")
    
    # Feature Flags
    ENABLE_RANSOMWARE_DETECTION = os.getenv("ENABLE_RANSOMWARE_DETECTION", "true").lower() == "true"
    ENABLE_PHISHING_DETECTION = os.getenv("ENABLE_PHISHING_DETECTION", "true").lower() == "true"
    ENABLE_DEEPFAKE_DETECTION = os.getenv("ENABLE_DEEPFAKE_DETECTION", "true").lower() == "true"
    ENABLE_NETWORK_ANOMALY_DETECTION = os.getenv("ENABLE_NETWORK_ANOMALY_DETECTION", "true").lower() == "true"
    
    # Create necessary directories
    Path(MODEL_PATH).mkdir(parents=True, exist_ok=True)
    Path(DATA_PATH).mkdir(parents=True, exist_ok=True)
    Path(LOG_DIR).mkdir(parents=True, exist_ok=True)


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    DEVICE = "cpu"


def get_config():
    """Get configuration based on environment"""
    env = os.getenv("ENVIRONMENT", "development").lower()
    if env == "production":
        return ProductionConfig()
    elif env == "testing":
        return TestingConfig()
    else:
        return DevelopmentConfig()


config = get_config()
