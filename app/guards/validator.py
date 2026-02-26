# app/guards/validator.py

from typing import List, Optional
from app.guards.schemas import GuardResult


BLOCKED_PHRASES = [
    "as an ai",
    "i don't have access",
    "based on general knowledge",
    "i am not sure",
    "cannot provide real-time",
]


class ResponseValidator:

    def validate(
        self,
        answer: str,
        retrieved_chunks: Optional[List[str]] = None,
        similarity_scores: Optional[List[float]] = None,
        similarity_threshold: float = 0.3,
    ) -> GuardResult:

        # 1️⃣ Empty answer check
        if not answer or answer.strip() == "":
            return GuardResult(
                is_valid=False,
                final_answer="The system could not generate a valid response.",
                reason="Empty LLM response"
            )

        lower_answer = answer.lower()

        # 2️⃣ Hallucination phrase detection
        for phrase in BLOCKED_PHRASES:
            if phrase in lower_answer:
                return GuardResult(
                    is_valid=False,
                    final_answer="The generated response may not be grounded in the provided documents.",
                    reason=f"Blocked phrase detected: {phrase}"
                )

        # 3️⃣ Retrieval confidence check
        if similarity_scores:
            max_score = max(similarity_scores)
            if max_score < similarity_threshold:
                return GuardResult(
                    is_valid=False,
                    final_answer="The retrieved context does not strongly match the question.",
                    reason="Low similarity score"
                )

        # 4️⃣ If everything looks good
        return GuardResult(
            is_valid=True,
            final_answer=answer,
            reason="Validated successfully"
        )