import os

class Config:
    """Application configuration"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database settings
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'database', 'scam_detection.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Upload settings
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_AUDIO_EXTENSIONS = {'mp3', 'wav', 'ogg', 'm4a', 'flac'}
    
    # Model settings
    MODEL_DIR = os.path.join(BASE_DIR, 'models')
    SMS_MODEL_PATH = os.path.join(MODEL_DIR, 'sms_classifier.pkl')
    VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer.pkl')
    
    # Language settings
    SUPPORTED_LANGUAGES = ['en', 'ta', 'hi']
    DEFAULT_LANGUAGE = 'en'
    
    # Whisper settings
    WHISPER_MODEL = 'base'  # Options: tiny, base, small, medium, large
    
    # Risk thresholds
    HIGH_RISK_THRESHOLD = 0.7
    SUSPICIOUS_THRESHOLD = 0.4
