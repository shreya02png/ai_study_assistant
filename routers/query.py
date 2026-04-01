
# routers/query.py — AI feature endpoints:
#   POST /query/ask       → Question answering (RAG)
#   POST /query/summarize → Summarize uploaded notes
#   POST /query/quiz      → Generate quiz from notes
#   GET  /query/history   → View past questions & answers

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from db.database import get_db
from models.models import User, QueryHistory
from utils.auth import get_current_user
from services.rag_service import retrieve_relevant_chunks
from services.groq_service import ask_groq, summarize_text, generate_quiz
router = APIRouter()


# ---------- Request Schemas ----------

class QuestionRequest(BaseModel):
    question: str

class SummarizeRequest(BaseModel):
    text: str           # Student pastes the notes they want summarized

class QuizRequest(BaseModel):
    text: str
    num_questions: int = 5


# ---------- Endpoints ----------

@router.post("/ask")
def ask_question(
    body: QuestionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Full RAG pipeline:
    1. Retrieve top relevant chunks from FAISS for this user
    2. Send chunks + question to Gemini
    3. Save question & answer to DB
    4. Return the answer
    """

    # Step 1 — Retrieve relevant chunks from vector store
    chunks = retrieve_relevant_chunks(
        user_id=current_user.id,
        query=body.question,
        top_k=5
    )

    if not chunks:
        raise HTTPException(
            status_code=404,
            detail="No uploaded notes found. Please upload your study material first."
        )

    # Step 2 — Ask Groq using retrieved context
    answer = ask_groq(question=body.question, context_chunks=chunks)

    # Step 3 — Save to query history in PostgreSQL
    history = QueryHistory(
        user_id=current_user.id,
        question=body.question,
        answer=answer
    )
    db.add(history)
    db.commit()

    return {
        "question": body.question,
        "answer": answer,
        "sources_used": len(chunks)   # how many chunks were used as context
    }


@router.post("/summarize")
def summarize(
    body: SummarizeRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Summarize notes that the student provides directly.
    No RAG needed here — the student provides the text directly.
    """
    if not body.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    summary = summarize_text(body.text)
    return {"summary": summary}


@router.post("/quiz")
def quiz(
    body: QuizRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Generate multiple-choice quiz questions from provided notes.
    """
    if not body.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    questions = generate_quiz(body.text, num_questions=body.num_questions)
    return {"quiz": questions}


@router.get("/history")
def query_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Return the last 20 questions and answers for this user.
    """
    records = (
        db.query(QueryHistory)
        .filter(QueryHistory.user_id == current_user.id)
        .order_by(QueryHistory.asked_at.desc())
        .limit(20)
        .all()
    )
    return [
        {
            "question": r.question,
            "answer": r.answer,
            "asked_at": r.asked_at
        }
        for r in records
    ]
