import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Application configuration."""
    
    # OpenAI API Key
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # Database Path
    DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "telecom.db")
    
    # Model Configuration
    MODEL_NAME = "gpt-4o" # Or "gpt-3.5-turbo" depending on budget/needs
    TEMPERATURE = 0
    
    # Vector Store Configuration
    CHROMA_PERSIST_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "chroma_db")

    @staticmethod
    def validate():
        """Validate that essential configuration is present."""
        if not Config.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY environment variable is not set.")
