from app.memory.vector_store import search
from app.memory.embeddings import embed

def build_context(prompt: str):
    q = embed(prompt)
    memory = search(q)
    return f"Context:\n{memory}\n\nTask:\n{prompt}"
