from config.settings import settings
from .ollama_client import OllamaClient
from .prompt_templates import PromptTemplates

class LLMInterface:
    def __init__(self):
        self.client = OllamaClient()
        self.templates = PromptTemplates()

    async def generate(self, user_message: str, context: str = None, history: list = None) -> str:
        prompt = self.templates.build_chat_prompt(user_message, context, history)
        response = await self.client.generate(prompt)
        return response

    async def generate_teaching(self, topic: str, task_type: str) -> str:
        prompt = self.templates.build_teaching_prompt(topic, task_type)
        response = await self.client.generate(prompt)
        return response