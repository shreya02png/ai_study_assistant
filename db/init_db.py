# ============================================================
# db/init_db.py — Run this ONCE to create all tables in PostgreSQL
# ============================================================
# Usage: python db/init_db.py

from db.database import Base, engine
from models.models import User, UploadedFile, QueryHistory   # import all models

def init():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)   # creates tables if they don't exist
    print("Done! Tables created successfully.")

if __name__ == "__main__":
    init()
