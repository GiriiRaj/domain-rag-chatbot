# app/prompt_builder/builder.py

from app.prompt_builder.templates import STRICT_RAG_TEMPLATE


class PromptBuilder:
    def __init__(self):
        pass

    def build(self, query: str, retrieved_chunks):
        """
        Builds a strict RAG prompt using retrieved chunks.
        """

        if not retrieved_chunks or len(retrieved_chunks) == 0:
            return None  # No context available

        # Join retrieved texts
        context_text = "\n\n".join(
            [chunk.text for chunk in retrieved_chunks]
        )

        prompt = STRICT_RAG_TEMPLATE.format(
            context=context_text,
            question=query
        )

        return prompt