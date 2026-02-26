# app/embeddings/__init__.py

from .embedder import LocalEmbedder
from .faiss_store import FAISSVectorStore

__all__ = ["LocalEmbedder", "FAISSVectorStore"]