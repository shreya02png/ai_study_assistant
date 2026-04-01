# models/models.py — Database table definitions (ORM models)

from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from db.database import Base


class User(Base):
    """Stores registered student accounts."""
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True, index=True)
    email         = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at    = Column(DateTime, default=datetime.utcnow)

    # A user can have many uploaded files
    files   = relationship("UploadedFile", back_populates="owner")
    queries = relationship("QueryHistory", back_populates="user")


class UploadedFile(Base):
    """Tracks every file a user uploads."""
    __tablename__ = "uploaded_files"

    id          = Column(Integer, primary_key=True, index=True)
    user_id     = Column(Integer, ForeignKey("users.id"))
    filename    = Column(String, nullable=False)
    file_path   = Column(String, nullable=False)   # local storage path
    uploaded_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="files")


class QueryHistory(Base):
    """Stores every question the student asked and the AI's answer."""
    __tablename__ = "query_history"

    id         = Column(Integer, primary_key=True, index=True)
    user_id    = Column(Integer, ForeignKey("users.id"))
    question   = Column(Text, nullable=False)
    answer     = Column(Text, nullable=False)
    asked_at   = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="queries")
