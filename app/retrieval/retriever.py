# app/retrieval/retriever.py

from app.retrieval.schemas import RetrievedChunk, RetrievalResult


class Retriever:
    def __init__(self, vector_store, embedding_model):
        self.vector_store = vector_store
        self.embedding_model = embedding_model

    def retrieve(self, query: str, top_k: int = 8) -> RetrievalResult:
        """
        Retrieve top_k most relevant chunks for a query.
        """

        if not query or query.strip() == "":
            return RetrievalResult(query=query, chunks=[])

        # 1️⃣ Embed query
        query_embedding = self.embedding_model.embed_query(query)

        # 2️⃣ Search FAISS
        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        # 3️⃣ Convert results into RetrievedChunk objects
        chunks = [
            RetrievedChunk(
                text=result.get("text", ""),   # now text exists
                score=0.0,                     # custom FAISS doesn't return scores
                metadata=result
            )
            for result in results
        ]

        return RetrievalResult(
            query=query,
            chunks=chunks
        )