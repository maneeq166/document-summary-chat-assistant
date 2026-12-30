from pydantic import BaseModel


class ChatRequest(BaseModel):
    document_id: str
    session_id: str
    question: str
