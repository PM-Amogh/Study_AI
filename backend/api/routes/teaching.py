from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.teaching.quiz_generator import QuizGenerator
from services.teaching.flashcard_generator import FlashcardGenerator
from services.teaching.answer_evaluator import AnswerEvaluator

router = APIRouter()
quiz_gen = QuizGenerator()
flashcard_gen = FlashcardGenerator()
answer_eval = AnswerEvaluator()

class QuizRequest(BaseModel):
    topic: str
    num_questions: int = 5
    question_types: list = ["multiple_choice"]

class FlashcardRequest(BaseModel):
    topic: str
    num_cards: int = 10

class AnswerRequest(BaseModel):
    question: str
    user_answer: str

@router.post("/quiz")
async def generate_quiz(request: QuizRequest):
    try:
        quiz = await quiz_gen.generate(request.topic, request.num_questions, request.question_types)
        return {"quiz": quiz}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/flashcards")
async def generate_flashcards(request: FlashcardRequest):
    try:
        cards = await flashcard_gen.generate(request.topic, request.num_cards)
        return {"flashcards": cards}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/evaluate")
async def evaluate_answer(request: AnswerRequest):
    try:
        evaluation = await answer_eval.evaluate(request.question, request.user_answer)
        return {"evaluation": evaluation}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))