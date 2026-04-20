import os
from dotenv import load_dotenv

load_dotenv()  # Load variables from .env

class Settings:
    CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")

settings = Settings()
if not settings.CLAUDE_API_KEY:
    raise ValueError("Missing CLAUDE_API_KEY in environment variables")