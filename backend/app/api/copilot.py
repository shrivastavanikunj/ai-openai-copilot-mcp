from fastapi import APIRouter
from app.core.context_builder import build_context
from app.core.openai_client import ask_llm

router = APIRouter()

@router.post("/")
def copilot(prompt: str):
    context = build_context(prompt)
    return ask_llm(context)
