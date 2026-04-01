# ============================================================
# db/database.py — PostgreSQL connection via SQLAlchemy
# ============================================================

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import settings

# Create the database engine using the connection string from config
engine = create_engine(settings.DATABASE_URL)

# Each request gets its own session (connection to DB)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# All models will inherit from this Base class
Base = declarative_base()


# Dependency — used in FastAPI route functions to get a DB session
def get_db():
    db = SessionLocal()
    try:
        yield db          # give the session to the route
    finally:
        db.close()        # always close when done
