from fastapi import APIRouter
from rag.rag_pipeline import ask_question

router = APIRouter()

@router.post("/chat")
def chat(query: str):
    response = ask_question(query)
    return response
