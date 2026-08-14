from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

from routers import auth, files, query

app = FastAPI(
    title="AI Study Assistant",
    description="RAG-based study assistant using Groq + FAISS",
    version="1.0.0"
)

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers (groups of related endpoints)
app.include_router(auth.router,  prefix="/auth",  tags=["Authentication"])
app.include_router(files.router, prefix="/files", tags=["File Upload"])
app.include_router(query.router, prefix="/query", tags=["AI Query"])

# Serve frontend folder as static files
app.mount("/frontend", StaticFiles(directory="frontend", html=True), name="frontend")

@app.get("/")
def root():
    return RedirectResponse(url="/frontend/index.html")
