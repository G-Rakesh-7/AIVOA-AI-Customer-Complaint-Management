"""
The ONLY file in the backend that reads environment variables directly.
Every other module imports config values from here — if an env var name
ever changes, this is the one file that needs editing.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # --- Groq / LLM ---
    GROQ_API_KEY: str = os.environ["GROQ_API_KEY"]
    GROQ_MODEL: str = os.environ.get("GROQ_MODEL", "llama-3.1-8b-instant")

    # --- MySQL ---
    MYSQL_HOST: str = os.environ.get("MYSQL_HOST", "localhost")
    MYSQL_PORT: str = os.environ.get("MYSQL_PORT", "3306")
    MYSQL_USER: str = os.environ.get("MYSQL_USER", "root")
    MYSQL_PASSWORD: str = os.environ.get("MYSQL_PASSWORD", "")
    MYSQL_DATABASE: str = os.environ.get("MYSQL_DATABASE", "aivoa")

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"mysql+pymysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}"
            f"@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DATABASE}"
        )

    # --- CORS ---
    CORS_ORIGIN: str = os.environ.get("CORS_ORIGIN", "http://localhost:5173")

    # --- Uploads ---
    UPLOAD_DIR: str = os.path.join(os.path.dirname(__file__), "..", "uploads")


settings = Settings()
