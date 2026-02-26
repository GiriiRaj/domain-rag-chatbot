# 🧠 Domain-Specific AI Chatbot using Retrieval-Augmented Generation (RAG)

## 📌 Project Overview

This project implements a **Domain-Specific AI Chatbot** using a
**Retrieval-Augmented Generation (RAG)** architecture.

The chatbot answers user queries strictly based on a predefined set of
domain-specific documents. It retrieves relevant information using
semantic vector search (FAISS + SentenceTransformer) and generates
grounded responses using **Google Gemini LLM**.

The system is designed to:

-   Prevent hallucinations\
-   Handle edge cases\
-   Follow modular, production-style architecture\
-   Separate frontend and backend clearly

This project focuses on correctness, system design, and AI engineering
principles rather than UI design.

------------------------------------------------------------------------

# 🎯 Objective

To design and build a chatbot that:

-   Accepts natural language questions\
-   Retrieves relevant document chunks\
-   Generates accurate responses grounded in source data\
-   Refuses to answer when information is unavailable\
-   Demonstrates production-style AI system design

------------------------------------------------------------------------

# 🏗️ System Architecture

## 🔄 High-Level Flow

User (Simple UI)\
↓\
FastAPI Backend (/query endpoint)\
↓\
Retriever (FAISS Vector Store)\
↓\
Prompt Builder\
↓\
Google Gemini LLM\
↓\
Guard Layer (Hallucination Prevention)\
↓\
JSON Response (Answer + Sources)\
↓\
Frontend Display

------------------------------------------------------------------------

# 🧱 Project Structure

    domain-rag-chatbot/
    │
    ├── app/
    │   ├── ingestion/          
    │   ├── chunking/           
    │   ├── embeddings/         
    │   ├── vector_store/       
    │   ├── retrieval/          
    │   ├── prompt_builder/     
    │   ├── llm/                
    │   ├── guards/             
    │   ├── api/                
    │   ├── ui/
    │   │   ├── templates/
    │   │   │   └── index.html
    │   │   └── static/
    │   │       ├── style.css
    │   │       └── script.js
    │   └── main.py             
    │
    ├── data/                   
    ├── vector_store/           
    ├── requirements.txt
    ├── .env.example
    └── README.md

------------------------------------------------------------------------

# 🧩 Core Components

## 1️⃣ Ingestion Layer

-   Loads PDF, DOCX, and TXT documents
-   Cleans and validates content
-   Removes duplicates
-   Handles empty documents

## 2️⃣ Chunking Layer

-   Splits documents into manageable chunks
-   Preserves metadata (source filename, chunk ID)

## 3️⃣ Embedding Layer

Uses **SentenceTransformer** to generate dense vector embeddings.

### Why SentenceTransformer?

-   Open-source and lightweight\
-   No dependency on paid embedding APIs\
-   Strong semantic similarity performance

## 4️⃣ Vector Store (FAISS)

-   Stores embeddings locally
-   Performs fast similarity search
-   Saves index persistently

## 5️⃣ Retrieval Layer

-   Retrieves Top-K relevant chunks
-   Handles no-result cases

## 6️⃣ Prompt Builder Layer

-   Injects only retrieved chunks
-   Strict instruction: "Answer only from the provided context."

## 7️⃣ LLM Layer

Uses **Google Gemini** for grounded response generation.

## 8️⃣ Guard Layer

If insufficient context: "I cannot find this information in the provided
documents."

## 9️⃣ API Layer (FastAPI)

Returns structured JSON response:

{ "answer": "The gift cheque of Rs 10,000/- will be given to the newly
weds.", "sources": \["HR-Policies-Manuals.pdf"\] }

------------------------------------------------------------------------

# 🖥️ Frontend

Frontend is integrated inside the FastAPI app using:

-   Jinja2 templates (`app/ui/templates/index.html`)
-   Static files (`app/ui/static/style.css`, `script.js`)

Features:

-   User input field
-   Sends query to backend `/query` endpoint
-   Displays generated answer
-   Displays source documents
-   Handles API errors gracefully

------------------------------------------------------------------------

# 🛡️ Hallucination Prevention Strategy

1.  Strict prompt constraints\
2.  Retrieval-first pipeline\
3.  Guard layer validation\
4.  Explicit fallback responses\
5.  Source attribution

------------------------------------------------------------------------

# ⚠️ Edge Cases Handled

-   Empty documents
-   Duplicate content
-   Long documents
-   No chunks retrieved
-   Out-of-domain queries
-   Vague user queries
-   API errors

------------------------------------------------------------------------

# 📦 Installation & Setup

## 1️⃣ Clone Repository

git clone `<repo-url>`{=html}\
cd domain-rag-chatbot

## 2️⃣ Install Dependencies

pip install -r requirements.txt

## 3️⃣ Add API Key

Create `.env` file:

GOOGLE_API_KEY=your_gemini_api_key

## 4️⃣ Build Vector Index (If Required)

python build_index.py

## 5️⃣ Run Backend

uvicorn app.main:app --reload

## 6️⃣ Access Application

Open browser:

http://127.0.0.1:8000

------------------------------------------------------------------------

# 🧠 Design Decisions

-   RAG instead of fine-tuning for flexibility and cost efficiency\
-   Modular layered architecture for scalability\
-   Local embeddings + FAISS for performance\
-   Guard layer to prevent hallucinations

------------------------------------------------------------------------

# 🚧 Limitations

-   Retrieval quality depends on embedding model\
-   No reranking model\
-   No hybrid search\
-   No conversation memory\
-   No automated evaluation metrics

------------------------------------------------------------------------

# 🔮 Future Improvements

-   Hybrid search (BM25 + vector)
-   Reranking model
-   Conversational memory
-   Caching layer
-   Monitoring & logging
-   Cloud deployment
-   Authentication support

------------------------------------------------------------------------

# ✅ Conclusion

This project demonstrates a complete RAG pipeline with strong system
design, hallucination prevention, and modular architecture suitable for
production extension.
