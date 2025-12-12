import logging
import time
import httpx
from app.config import settings

logger = logging.getLogger("ollama_client")

class OllamaClient:
    def __init__(self):
        self.base_url = settings.OLLAMA_API_URL
        self.api_key = settings.OLLAMA_API_KEY
        self.model = settings.MODEL_NAME

    async def generate_text(self, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        start = time.time()
        logger.info(f"Calling Ollama model={self.model}")

        try:
            async with httpx.AsyncClient(timeout=15) as client:
                response = await client.post(
                    url,
                    json=payload,
                    headers={"Authorization": f"Bearer {self.api_key}"}
                )
                response.raise_for_status()

        except httpx.TimeoutException:
            logger.error("Ollama request timed out")
            raise

        except httpx.HTTPStatusError as e:
            status = e.response.status_code
            logger.error(f"Ollama HTTP error status={status} message={e.response.text}")
            raise

        except Exception as e:
            logger.error(f"Ollama unknown error: {str(e)}")
            raise

        duration = round((time.time() - start) * 1000)
        logger.info(f"Ollama call complete duration_ms={duration}")

        data = response.json()
        return data.get("response", "")
