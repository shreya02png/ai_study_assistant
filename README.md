# 🎓 AI Study Assistant — RAG-Powered Learning Tool

> Upload your notes. Ask questions. Get instant AI answers — based only on your own study material.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green?style=flat-square&logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue?style=flat-square&logo=postgresql)
![FAISS](https://img.shields.io/badge/FAISS-Vector_DB-orange?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3-purple?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📌 What is this?

**AI Study Assistant** is a full-stack AI application that allows students to:
- Upload PDFs or text notes
- Ask questions answered **only from their own uploaded material** (RAG)
- Get chapter summaries in bullet points
- Auto-generate multiple choice quiz questions
- Track their full query history
- Delete uploaded files anytime

Built as a **Final Year Project** using FastAPI, FAISS, Sentence Transformers, and Groq AI (LLaMA 3).

---

## 🖥️ Pages

| Page | Description |
|------|-------------|
| 🔐 Login / Signup | JWT-based authentication |
| 📤 Dashboard | Upload & delete PDFs or .txt files |
| 💬 Ask AI | Question answering via RAG pipeline |
| 📝 Summarize | Summarize any chapter or notes |
| 🎯 Quiz Generator | Auto MCQ generation |
| 🕓 History | View all past questions & answers |

---

## 🏗️ Project Structure

```
AI_STUDY_ASSISTANT/
│
├── main.py                  # FastAPI app entry point
├── config.py                # Environment variables
├── requirements.txt         # Python dependencies
├── .env.example             # Environment template
│
├── db/
│   ├── database.py          # PostgreSQL connection (SQLAlchemy)
│   └── init_db.py           # Create database tables
│
├── models/
│   └── models.py            # User, UploadedFile, QueryHistory
│
├── routers/
│   ├── auth.py              # Signup & Login endpoints
│   ├── files.py             # File upload, listing & delete
│   └── query.py             # Ask, Summarize, Quiz, History
│
├── services/
│   ├── groq_service.py      # Groq AI API calls (LLaMA 3)
│   └── rag_service.py       # Chunking + FAISS embeddings + retrieval
│
├── utils/
│   └── auth.py              # JWT + bcrypt helpers
│
└── frontend/
    ├── index.html           # Login / Signup page
    ├── dashboard.html       # File upload & delete page
    ├── ask.html             # Ask AI / Summarize / Quiz
    └── history.html         # Query history
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI + Uvicorn |
| Database | PostgreSQL + SQLAlchemy |
| Authentication | JWT (python-jose) + bcrypt |
| PDF Extraction | PyMuPDF (fitz) |
| Embeddings | Sentence Transformers (all-MiniLM-L6-v2) |
| Vector Database | FAISS (Facebook AI) |
| AI Model | Groq API (LLaMA 3) |
| Frontend | HTML, CSS, Vanilla JavaScript |

---

## 🚀 How RAG Works in This Project

```
Student uploads PDF
        ↓
Text extracted from PDF (PyMuPDF)
        ↓
Text split into chunks (500 chars with overlap)
        ↓
Each chunk converted to embedding (Sentence Transformers)
        ↓
Embeddings stored in FAISS vector database
        ↓
Student asks a question
        ↓
Question converted to embedding
        ↓
FAISS finds top 5 most relevant chunks
        ↓
Chunks + Question sent to Groq AI (LLaMA 3)
        ↓
AI answers ONLY from the given chunks
        ↓
Answer returned to student ✅
```

---

## 🛠️ Local Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ai-study-assistant.git
cd ai-study-assistant
```

### 2. Create virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup environment variables
```bash
cp .env.example .env
```
Edit `.env` with your values:
```env
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/study_assistant
SECRET_KEY=your-random-secret-key
GROQ_API_KEY=your-groq-api-key
UPLOAD_DIR=uploads
FAISS_INDEX_PATH=faiss_store
```

### 5. Create PostgreSQL database
Create a database named `study_assistant` in pgAdmin or via terminal:
```sql
CREATE DATABASE study_assistant;
```

### 6. Initialize database tables
```bash
python -m db.init_db
```

### 7. Run the server
```bash
uvicorn main:app --reload
```

### 8. Open in browser
```
http://localhost:8000/frontend/index.html
```

---

## 📡 API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/auth/signup` | Register new user | ✅ |
| POST | `/auth/login` | Login, get JWT token | ✅ |
| POST | `/files/upload` | Upload PDF or .txt | ✅ |
| GET | `/files/my-files` | List uploaded files | ✅ |
| DELETE | `/files/delete/{file_id}` | Delete a file | ✅ |
| POST | `/query/ask` | Ask question (RAG) | ✅ |
| POST | `/query/summarize` | Summarize text | ✅ |
| POST | `/query/quiz` | Generate quiz | ✅ |
| GET | `/query/history` | View query history | ✅ |

Interactive API docs available at:
```
http://localhost:8000/docs
```

---

## 🔐 Environment Variables

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | PostgreSQL connection string |
| `SECRET_KEY` | JWT signing secret |
| `GROQ_API_KEY` | Groq API key (free at console.groq.com) |
| `UPLOAD_DIR` | Folder to store uploaded files |
| `FAISS_INDEX_PATH` | Folder to store FAISS vector index |

---

## 📸 Screenshots

### 🔐 Login Page
![Login](screenshots/login.png)

### 📤 Dashboard
![Dashboard](screenshots/dashboard.png)

### 💬 Ask AI
![Ask AI](screenshots/ask.png)

### 🕓 History
![History](screenshots/history.png)

---

## 🙋 Author

**Shreya Suman**
Year — 2025

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
