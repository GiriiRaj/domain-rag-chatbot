import os
from dotenv import load_dotenv

from app.embeddings.embedder import LocalEmbedder
from app.embeddings.faiss_store import FAISSVectorStore
from app.retrieval.retriever import Retriever
from app.llm.llm_service import LLMService
from app.prompt_builder.builder import PromptBuilder
from app.guards.validator import ResponseValidator

load_dotenv()
print("Loaded Gemini API Key:", os.getenv("GEMINI_API_KEY"))

embedding_model = LocalEmbedder()

# ⚠️ IMPORTANT — MiniLM output dimension = 384
vector_store = FAISSVectorStore(dim=384)
vector_store.load("vector_index")

retriever = Retriever(
    vector_store=vector_store,
    embedding_model=embedding_model
)

# 🔁 Use Gemini API key
llm = LLMService(api_key=os.getenv("GEMINI_API_KEY"))

prompt_builder = PromptBuilder()
validator = ResponseValidator()