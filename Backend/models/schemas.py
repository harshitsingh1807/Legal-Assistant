from pydantic import BaseModel
from typing import Optional, List


# 🔹 Request schema for chat
class ChatRequest(BaseModel):
    question: str


# 🔹 Response schema for chat
class ChatResponse(BaseModel):
    response: str


# 🔹 Optional: With context (advanced)
class ChatResponseWithContext(BaseModel):
    response: str
    context: Optional[List[str]] = None


# 🔹 Document generation request (future feature)
class DocumentRequest(BaseModel):
    document_type: str   # e.g., "rent agreement"
    details: str         # user input


# 🔹 Document generation response
class DocumentResponse(BaseModel):
    document: str


# 🔹 Health check (optional)
class HealthResponse(BaseModel):
    status: str