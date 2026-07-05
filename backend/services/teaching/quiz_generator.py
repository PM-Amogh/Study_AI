import json
import re
from services.llm.llm_interface import LLMInterface

class QuizGenerator:
    def __init__(self):
        self.llm = LLMInterface()

    async def generate(self, topic: str, num_questions: int = 5, question_types: list = None) -> dict:
        prompt = f"""Generate {num_questions} multiple choice questions about {topic}. 
Format your response as a valid JSON array with this exact structure:
[
  {{"question": "question text", "options": ["A", "B", "C", "D"], "answer": "A"}}
]
Only output the JSON, nothing else."""

        result = await self.llm.generate(prompt)
        
        try:
            questions = self._parse_quiz_response(result, num_questions)
        except Exception:
            questions = self._generate_fallback_questions(topic, num_questions)
        
        return {"topic": topic, "questions": questions}

    def _parse_quiz_response(self, response: str, num_questions: int) -> list:
        json_match = re.search(r'\[.*\]', response, re.DOTALL)
        if json_match:
            questions_data = json.loads(json_match.group())
            return [
                {
                    "id": i + 1,
                    "question": q.get("question", f"Question {i + 1}"),
                    "options": q.get("options", ["A", "B", "C", "D"]),
                    "answer": q.get("answer", "A")
                }
                for i, q in enumerate(questions_data[:num_questions])
            ]
        raise ValueError("Could not parse quiz response")

    def _generate_fallback_questions(self, topic: str, num_questions: int) -> list:
        return [
            {
                "id": i + 1,
                "question": f"Question {i + 1} about {topic}",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "answer": "A"
            }
            for i in range(num_questions)
        ]