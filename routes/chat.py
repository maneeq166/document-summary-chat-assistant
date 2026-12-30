from fastapi import APIRouter, HTTPException
from models.schemas import ChatRequest
from services.chat import chat_with_document

router = APIRouter()


@router.post("/")
async def chat(request: ChatRequest):
    try:
        return chat_with_document(
            document_id=request.document_id,
            session_id=request.session_id,
            question=request.question
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
