import json
import re
from services.llm.llm_interface import LLMInterface

class FlashcardGenerator:
    def __init__(self):
        self.llm = LLMInterface()

    async def generate(self, topic: str, num_cards: int = 10) -> dict:
        prompt = f"""Generate {num_cards} flashcards about {topic}. 
Format your response as a valid JSON array with this exact structure:
[
  {{"front": "term", "back": "definition"}}
]
Only output the JSON, nothing else."""

        result = await self.llm.generate(prompt)
        
        try:
            cards = self._parse_flashcard_response(result, num_cards)
        except Exception:
            cards = self._generate_fallback_cards(topic, num_cards)
        
        return {"topic": topic, "flashcards": cards}

    def _parse_flashcard_response(self, response: str, num_cards: int) -> list:
        json_match = re.search(r'\[.*\]', response, re.DOTALL)
        if json_match:
            cards_data = json.loads(json_match.group())
            return [
                {
                    "id": i + 1,
                    "front": c.get("front", f"Term {i + 1}"),
                    "back": c.get("back", f"Definition for term {i + 1}")
                }
                for i, c in enumerate(cards_data[:num_cards])
            ]
        raise ValueError("Could not parse flashcard response")

    def _generate_fallback_cards(self, topic: str, num_cards: int) -> list:
        return [
            {
                "id": i + 1,
                "front": f"Term {i + 1}",
                "back": f"Definition for term {i + 1}"
            }
            for i in range(num_cards)
        ]