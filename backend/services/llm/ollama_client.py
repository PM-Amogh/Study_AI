import httpx
from config.settings import settings
import logging

logger = logging.getLogger(__name__)

class OllamaClient:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL

    async def generate(self, prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={"model": self.model, "prompt": prompt, "stream": False}
                )
                response.raise_for_status()
                result = response.json()
                return result.get("response", "")
        except httpx.ConnectError:
            logger.error(f"Could not connect to Ollama at {self.base_url}. Make sure Ollama is running.")
            return "Error: Could not connect to Ollama. Please ensure Ollama is running on your system."
        except httpx.TimeoutException:
            logger.error("Ollama request timed out")
            return "Error: Request to Ollama timed out. Please try again."
        except Exception as e:
            logger.error(f"Error calling Ollama: {e}")
            return f"Error: {str(e)}"

    async def chat(self, messages: list) -> str:
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.base_url}/api/chat",
                    json={"model": self.model, "messages": messages, "stream": False}
                )
                response.raise_for_status()
                result = response.json()
                return result.get("message", {}).get("content", "")
        except httpx.ConnectError:
            logger.error(f"Could not connect to Ollama at {self.base_url}. Make sure Ollama is running.")
            return "Error: Could not connect to Ollama. Please ensure Ollama is running on your system."
        except httpx.TimeoutException:
            logger.error("Ollama request timed out")
            return "Error: Request to Ollama timed out. Please try again."
        except Exception as e:
            logger.error(f"Error calling Ollama: {e}")
            return f"Error: {str(e)}"