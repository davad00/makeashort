"""Configuration settings for the video analysis tool."""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Google Gemini API settings
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    GEMINI_MODEL = 'gemini-1.5-flash'
    
    # Video processing settings
    FRAME_EXTRACTION_INTERVAL = 2  # Extract frame every 2 seconds
    MAX_FRAMES_PER_REQUEST = 10    # Limit frames sent to AI per request
    
    # Analysis settings
    INTERESTING_THRESHOLD = 0.7    # Minimum score for "interesting" content
    MIN_SEGMENT_DURATION = 3       # Minimum duration for a segment (seconds)
    MAX_SEGMENT_DURATION = 30      # Maximum duration for a segment (seconds)
    
    # Output settings
    OUTPUT_FORMAT = 'mp4'
    OUTPUT_QUALITY = 'high'
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present."""
        if not cls.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY environment variable is required. "
                           "Please create a .env file with your API key.")
        return True
