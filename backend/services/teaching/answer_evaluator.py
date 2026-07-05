from services.llm.llm_interface import LLMInterface

class AnswerEvaluator:
    def __init__(self):
        self.llm = LLMInterface()

    async def evaluate(self, question: str, user_answer: str) -> dict:
        prompt = f"Evaluate this answer to the question: '{question}'. User's answer: '{user_answer}'. Provide feedback on accuracy and completeness."
        result = await self.llm.generate(prompt)
        
        return {
            "question": question,
            "user_answer": user_answer,
            "feedback": result,
            "score": 85
        }