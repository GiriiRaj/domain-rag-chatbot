# build_index.py

import os
from dotenv import load_dotenv

from app.ingestion.loader import DocumentLoader
from app.chunking.chunker import TextChunker
from app.chunking.strategy import RecursiveChunking
from app.embeddings.embedder import LocalEmbedder
from app.embeddings.faiss_store import FAISSVectorStore

load_dotenv()

DATA_PATH = "data"
INDEX_PATH = "vector_index"


def main():
    print("🚀 Starting Index Build Process...")

    loader = DocumentLoader()
    documents = []

    # 1️⃣ Load files
    for file_name in os.listdir(DATA_PATH):

        if not file_name.lower().endswith((".pdf", ".txt", ".docx")):
            continue

        file_path = os.path.join(DATA_PATH, file_name)

        if os.path.isfile(file_path):
            try:
                doc = loader.load(file_path)
                documents.append(doc)
                print(f"✅ Loaded: {file_name}")
            except Exception as e:
                print(f"⚠️ Skipped {file_name}: {e}")

    print(f"\n📄 Total loaded documents: {len(documents)}")

    if not documents:
        print("❌ No valid documents found. Exiting.")
        return

    # 2️⃣ Chunk documents (smaller chunks for better retrieval)
    strategy = RecursiveChunking(chunk_size=300)
    chunker = TextChunker(strategy=strategy)

    all_chunks = []

    for doc in documents:
        chunks = chunker.chunk_text(
            text=doc["text"],
            document_id=doc["file_hash"],
            metadata={"source": doc["file_name"]}
        )
        all_chunks.extend(chunks)

    print(f"✂️ Created {len(all_chunks)} chunks")

    if not all_chunks:
        print("❌ No chunks created. Exiting.")
        return

    # 3️⃣ Generate embeddings (LOCAL)
    embedder = LocalEmbedder()

    texts = [chunk.content for chunk in all_chunks]

    # 🔥 CRITICAL FIX — STORE TEXT INSIDE METADATA
    metadata = [
        {
            "source": chunk.metadata.get("source"),
            "text": chunk.content
        }
        for chunk in all_chunks
    ]

    print("🧠 Generating embeddings...")
    embeddings = embedder.embed_texts(texts)

    # 4️⃣ Store in FAISS (MiniLM = 384 dimensions)
    vector_store = FAISSVectorStore(dim=384)
    vector_store.add_embeddings(embeddings, metadata)

    os.makedirs(INDEX_PATH, exist_ok=True)
    vector_store.save(INDEX_PATH)

    print("\n🎉 Index built and saved successfully!")
    print(f"📦 Saved at: {INDEX_PATH}/")


if __name__ == "__main__":
    main()