from langchain_groq import ChatGroq

from app.config import (
    GROQ_API_KEY,
    LLM_MODEL,
)


class LLM:

    def __init__(self):

        self.llm = ChatGroq(
            groq_api_key=GROQ_API_KEY,
            model_name=LLM_MODEL,
            temperature=0,
        )

    def generate(self, prompt: str) -> str:
        """
        Generate response from Groq.
        """

        response = self.llm.invoke(prompt)

        return response.content