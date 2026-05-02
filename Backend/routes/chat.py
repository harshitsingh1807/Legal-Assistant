from fastapi import APIRouter
from services.ai_service import get_legal_answer
from services.retriever import*

router = APIRouter()

@router.post("/chat")
def chat(query: str):
    context = retrieve_context(query)
    answer = get_legal_answer(query, context)
    return {"response": answer}