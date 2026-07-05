from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ChatMessage(BaseModel):
    id: Optional[int] = None
    session_id: str
    role: str
    content: str
    timestamp: datetime = None