import json
from services.llm.llm_interface import LLMInterface
import re

class ConceptAnalyzer:
    def __init__(self):
        self.llm = LLMInterface()

    async def analyze(self, text: str) -> dict:
        prompt = f"Analyze the following text and identify key concepts: {text[:500]}"
        result = await self.llm.generate(prompt)
        
        return {"concepts": [{"name": "Concept", "details": result}]}