import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.rag import RAG

app = FastAPI(
    title="RAG Chatbot API",
    version="1.0.0",
    description="Retrieval-Augmented Generation Chatbot using Groq + ChromaDB",
)

rag = RAG()

class ChatRequest(BaseModel):
    question: str



@app.get("/")
def home():
    return {
        "message": "RAG Chatbot API is Running 🚀"
    }



@app.post("/chat")
def chat(request: ChatRequest):

    try:

        start_time = time.time()

        result = rag.ask(request.question)

        end_time = time.time()

        result["response_time"] = (
            f"{round(end_time - start_time, 2)} sec"
        )

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )