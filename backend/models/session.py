from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Session(BaseModel):
    id: Optional[int] = None
    session_id: str
    created_at: datetime = None
    last_active: datetime = None