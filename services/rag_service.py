# services/rag_service.py — The core RAG (Retrieval-Augmented
# Generation) engine:
#   1. Split text into chunks
#   2. Convert chunks to embeddings (sentence-transformers)
#   3. Store embeddings in FAISS (vector database)
#   4. Retrieve top-k relevant chunks for a user query

import os
import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from config import settings

# Load the embedding model once at startup (free, runs locally)
# "all-MiniLM-L6-v2" is fast and good enough for study material
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Dimension of the embeddings produced by the above model
EMBEDDING_DIM = 384


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """
    Split a long text into smaller overlapping chunks.

    Why overlap? So that context isn't lost at chunk boundaries.
    Example: chunk_size=500 means each chunk has ~500 characters,
    and overlap=50 means consecutive chunks share 50 chars.
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap  
    return chunks


def get_index_paths(user_id: int):
    """
    Returns paths to this user's FAISS index and chunk store.
    Each user gets their own FAISS index so their content stays isolated.
    """
    base = os.path.join(settings.FAISS_INDEX_PATH, str(user_id))
    os.makedirs(base, exist_ok=True)
    return (
        os.path.join(base, "index.faiss"),   # vector index
        os.path.join(base, "chunks.pkl"),    # original text chunks (for retrieval)
    )


def store_embeddings(user_id: int, text: str):
    """
    Full pipeline: text → chunks → embeddings → FAISS index.

    Called after a user uploads a file.
    """
    index_path, chunks_path = get_index_paths(user_id)

    # Step 1: Split into chunks
    chunks = chunk_text(text)

    # Step 2: Embed all chunks at once (batch processing is faster)
    embeddings = embedding_model.encode(chunks, show_progress_bar=False)
    embeddings = np.array(embeddings, dtype="float32")

    # Step 3: Load existing FAISS index if it exists (so we can ADD to it)
    if os.path.exists(index_path):
        index = faiss.read_index(index_path)
        with open(chunks_path, "rb") as f:
            existing_chunks = pickle.load(f)
    else:
        # Create a new flat L2 (Euclidean distance) index
        index = faiss.IndexFlatL2(EMBEDDING_DIM)
        existing_chunks = []

    # Step 4: Add new embeddings to the index
    index.add(embeddings)

    # Step 5: Save updated index and chunks to disk
    faiss.write_index(index, index_path)
    with open(chunks_path, "wb") as f:
        pickle.dump(existing_chunks + chunks, f)


def retrieve_relevant_chunks(user_id: int, query: str, top_k: int = 5) -> list[str]:
    """
    Find the top_k most relevant text chunks for a given query.

    Steps:
    1. Embed the query using the same model
    2. Search the FAISS index for nearest neighbors
    3. Return the matching text chunks
    """
    index_path, chunks_path = get_index_paths(user_id)

    # If user hasn't uploaded anything yet
    if not os.path.exists(index_path):
        return []

    # Load index and stored chunks
    index = faiss.read_index(index_path)
    with open(chunks_path, "rb") as f:
        chunks = pickle.load(f)

    # Embed the user's question
    query_embedding = embedding_model.encode([query])
    query_embedding = np.array(query_embedding, dtype="float32")

    # Search: returns distances (D) and indices (I) of top_k closest chunks
    D, I = index.search(query_embedding, top_k)

    # I[0] contains the indices of matching chunks
    relevant = [chunks[i] for i in I[0] if i < len(chunks)]
    return relevant
