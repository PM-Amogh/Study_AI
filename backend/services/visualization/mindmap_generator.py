from services.llm.llm_interface import LLMInterface

class MindMapGenerator:
    def __init__(self):
        self.llm = LLMInterface()

    async def generate(self, topic: str, max_nodes: int = 20, layout: str = "force_directed") -> dict:
        prompt = f"Generate a mind map structure for '{topic}'. List main topics and subtopics as JSON."
        result = await self.llm.generate(prompt)
        
        return {
            "topic": topic,
            "layout": layout,
            "nodes": [
                {"id": "1", "label": topic, "children": ["2", "3", "4"]},
                {"id": "2", "label": "Concept 1"},
                {"id": "3", "label": "Concept 2"},
                {"id": "4", "label": "Concept 3"}
            ]
        }