"""
Weather Chatbot Configuration Helper
"""
import os
from dotenv import load_dotenv

def setup_environment():
    """Load and validate environment variables"""
    load_dotenv()
    
    config = {
        'gemini_api_key': os.getenv('GEMINI_API_KEY'),
        'openweather_api_key': os.getenv('OPENWEATHER_API_KEY')
    }
    
    return config

def validate_config(config):
    """Validate that required configurations are present"""
    issues = []
    
    if not config['gemini_api_key']:
        issues.append("GEMINI_API_KEY is missing")
    
    if not config['openweather_api_key'] or config['openweather_api_key'] == 'your_openweather_api_key_here':
        issues.append("OPENWEATHER_API_KEY is not configured (weather data will be limited)")
    
    return issues