# app/llm/llm_service.py

import google.generativeai as genai
from app.llm.config import MODEL_NAME, TEMPERATURE, MAX_TOKENS, TOP_P
from app.llm.schemas import LLMResponse


class LLMService:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(MODEL_NAME)

    def generate_response(self, prompt: str) -> LLMResponse:

        if not prompt or prompt.strip() == "":
            return LLMResponse(
                answer="Invalid prompt.",
                model_used=MODEL_NAME,
                tokens_used=None
            )

        try:
            response = self.model.generate_content(
                prompt,
                generation_config={
                    "temperature": TEMPERATURE,
                    "top_p": TOP_P,
                    "max_output_tokens": MAX_TOKENS,
                }
            )

            return LLMResponse(
                answer=response.text,
                model_used=MODEL_NAME,
                tokens_used=None
            )

        except Exception as e:
            return LLMResponse(
                answer=f"LLM generation failed: {str(e)}",
                model_used=MODEL_NAME,
                tokens_used=None
            )