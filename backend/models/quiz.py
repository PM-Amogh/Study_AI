from pydantic import BaseModel
from typing import List, Optional

class Question(BaseModel):
    id: int
    question: str
    options: List[str]
    answer: str

class Quiz(BaseModel):
    id: Optional[int] = None
    topic: str
    questions: List[Question]