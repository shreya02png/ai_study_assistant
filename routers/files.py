# routers/files.py — File upload endpoint
#   - Accept PDF or .txt files
#   - Extract text from PDF using PyMuPDF
#   - Store embeddings in FAISS via rag_service
#   - Save file metadata to PostgreSQL

import os
import fitz   # PyMuPDF — for reading PDFs
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from config import settings
from db.database import get_db
from models.models import User, UploadedFile
from utils.auth import get_current_user
from services.rag_service import store_embeddings

router = APIRouter()

# Make sure the upload folder exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract all text from a PDF file using PyMuPDF (fitz).
    Iterates through every page and joins the text.
    """
    text = ""
    with fitz.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text()   # extract plain text from each page
    return text


def extract_text_from_txt(file_path: str) -> str:
    """Read a plain text file."""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)   # JWT protected
):
    """
    Upload a PDF or .txt file.

    Steps:
    1. Save file to disk
    2. Extract text based on file type
    3. Convert text to embeddings and store in FAISS
    4. Save file metadata to PostgreSQL
    """

    # Step 1 — Validate file type
    allowed_types = ["application/pdf", "text/plain"]
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Only PDF and .txt files are supported")

    # Step 2 — Save file to disk
    file_path = os.path.join(settings.UPLOAD_DIR, f"{current_user.id}_{file.filename}")
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # Step 3 — Extract text based on file type
    if file.content_type == "application/pdf":
        text = extract_text_from_pdf(file_path)
    else:
        text = extract_text_from_txt(file_path)

    if not text.strip():
        raise HTTPException(status_code=400, detail="Could not extract any text from the file")

    # Step 4 — Store embeddings in FAISS vector store
    store_embeddings(user_id=current_user.id, text=text)

    # Step 5 — Save metadata to PostgreSQL
    record = UploadedFile(
        user_id=current_user.id,
        filename=file.filename,
        file_path=file_path
    )
    db.add(record)
    db.commit()

    return {
        "message": "File uploaded and processed successfully",
        "filename": file.filename,
        "characters_extracted": len(text)
    }


@router.get("/my-files")
def list_my_files(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Return a list of all files the logged-in user has uploaded."""
    files = db.query(UploadedFile).filter(UploadedFile.user_id == current_user.id).all()
    return [
        {"id": f.id, "filename": f.filename, "uploaded_at": f.uploaded_at}
        for f in files
    ]
    
    
    
    import shutil

@router.delete("/delete/{file_id}")
def delete_file(
    file_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Step 1 — Find file in database
    file = db.query(UploadedFile).filter(
        UploadedFile.id == file_id,
        UploadedFile.user_id == current_user.id  # make sure it belongs to this user
    ).first()

    if not file:
        raise HTTPException(status_code=404, detail="File not found")

    # Step 2 — Delete physical file from disk
    if os.path.exists(file.file_path):
        os.remove(file.file_path)

    # Step 3 — Delete record from PostgreSQL
    db.delete(file)
    db.commit()

    return {"message": f"{file.filename} deleted successfully"}
