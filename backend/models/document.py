from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Document(BaseModel):
    id: Optional[int] = None
    filename: str
    file_type: str
    file_path: str
    processed: bool = False
    uploaded_at: datetime = None