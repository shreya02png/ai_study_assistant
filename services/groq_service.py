# # services/groq_service.py — All Groq API calls
# #   - Answer questions based on context
# #   - Summarize notes
# #   - Generate quiz questions

from groq import Groq
from config import settings

client = Groq(api_key=settings.GROQ_API_KEY)
MODEL = "llama-3.3-70b-versatile"


def ask_groq(question: str, context_chunks: list[str]) -> str:
    """
    Answer a student's question using ONLY the retrieved context chunks.
    """
    context = "\n\n---\n\n".join(context_chunks)

    prompt = f"""You are an AI study assistant. Answer the student's question 
based ONLY on the context provided below. If the answer is not in the context, 
say "I could not find this in your uploaded notes."

=== CONTEXT FROM UPLOADED NOTES ===
{context}

=== STUDENT QUESTION ===
{question}

=== YOUR ANSWER ==="""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


def summarize_text(text: str) -> str:
    """
    Summarize a large block of text (e.g., full chapter notes).
    """
    prompt = f"""You are an AI study assistant. Summarize the following study 
notes in a clear, concise way. Use bullet points for key concepts.

=== NOTES ===
{text}

=== SUMMARY ==="""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


def generate_quiz(text: str, num_questions: int = 5) -> str:
    """
    Generate multiple-choice quiz questions from the study notes.
    """
    prompt = f"""You are an AI study assistant. Create {num_questions} multiple 
choice quiz questions based on the following study notes. 
Format: 
Q1. [Question]
a) Option  b) Option  c) Option  d) Option
Answer: [correct option]

=== NOTES ===
{text}

=== QUIZ ==="""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

