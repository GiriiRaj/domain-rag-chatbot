from fastapi import APIRouter, HTTPException
from app.api.schemas import QueryRequest, QueryResponse
from app.api.dependencies import retriever, llm, prompt_builder, validator

router = APIRouter()

@router.post("/ask", response_model=QueryResponse)
def ask_question(request: QueryRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    # 🔹 Retrieve documents
    retrieval_result = retriever.retrieve(question)
    documents = retrieval_result.chunks  # Extract chunks list

    # 🔍 DEBUG PRINT (PUT IT HERE)
    print("\n--- RETRIEVED CHUNKS ---")
    for chunk in documents:
        print(chunk.text[:300])
        print("SOURCE:", chunk.metadata)
        print("----------------------")

    if not documents:
        return QueryResponse(
            answer="I could not find relevant information in the knowledge base.",
            sources=[]
        )

    # 🔹 Build prompt
    prompt = prompt_builder.build(question, documents)

    # 🔹 Generate answer
    llm_response = llm.generate_response(prompt)
    raw_answer = llm_response.answer

    # 🔹 Validate response
    guard_result = validator.validate(raw_answer, documents)
    final_answer = guard_result.final_answer

    sources = [doc.metadata.get("source", "unknown") for doc in documents]

    return QueryResponse(
        answer=final_answer,
        sources=sources
    )