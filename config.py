# # ============================================================
# # config.py — All environment variables / settings
# # ============================================================
# # Create a .env file in your project root with these values.

# from pydantic_settings import BaseSettings

# class Settings(BaseSettings):
#     # PostgreSQL connection string
#     DATABASE_URL: str = "postgresql://user:password@localhost:5432/study_assistant"

#     # JWT secret key — change this to a long random string in production
#     SECRET_KEY: str = "your-very-secret-key"
#     ALGORITHM: str = "HS256"
#     ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24   # 1 day

#     # Google Gemini API key
#     GEMINI_API_KEY: str = "your-gemini-api-key"

#     # Where uploaded files are saved locally
#     UPLOAD_DIR: str = "uploads"

#     # Where FAISS index is saved
#     FAISS_INDEX_PATH: str = "faiss_store"

#     class Config:
#         env_file = ".env"   # reads values from .env automatically

# settings = Settings()


# ============================================================
# config.py — All environment variables / settings
# ============================================================
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # PostgreSQL connection string
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/study_assistant"

    # JWT secret key — change this to a long random string in production
    SECRET_KEY: str = "your-very-secret-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24   # 1 day

    # Google Gemini API key (can remove if not using)
    GEMINI_API_KEY: str = "your-gemini-api-key"

    # Groq API key
    GROQ_API_KEY: str = "your-groq-api-key"   # ← ADD THIS LINE

    # Where uploaded files are saved locally
    UPLOAD_DIR: str = "uploads"

    # Where FAISS index is saved
    FAISS_INDEX_PATH: str = "faiss_store"

    class Config:
        env_file = ".env"

settings = Settings()