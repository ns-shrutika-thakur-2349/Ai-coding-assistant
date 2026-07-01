from fastapi import APIRouter

from llm.groq_client import generate_response

router = APIRouter()


@router.get("/")
async def home():
    return {"message": "AI Coding Assistant"}


@router.get("/health")
async def health():
    return {"status": "healthy"}


@router.get("/test-llm")
async def test_llm():
    response = generate_response("Say hello in one sentence.")

    return {
        "response": response
    }