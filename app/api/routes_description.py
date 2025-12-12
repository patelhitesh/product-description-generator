from fastapi import APIRouter, HTTPException
import logging
from app.models.description_requests import DescriptionRequest
from app.models.description_response import DescriptionResponse
from app.services.ollama_client import OllamaClient

router = APIRouter()
logger = logging.getLogger("description_api")
ollama = OllamaClient()

@router.post("/v1/generate-description", response_model=DescriptionResponse)
async def generate_description(payload: DescriptionRequest):
    logger.info(f"Received generation request product={payload.productName} tone={payload.tone}")

    prompt = f"""
You are a marketing copywriter.
Write a short campaign description for the product:
Product: {payload.productName}
Tone: {payload.tone}

Constraints:
1. Max 2 sentences.
2. Match the requested tone.
Return only the description.
"""

    logger.info("Generated prompt for Ollama")

    try:
        text = await ollama.generate_text(prompt)
    except Exception:
        logger.error("Failed to generate text from Ollama")
        raise HTTPException(status_code=502, detail="Failed to generate text")

    logger.info("Returning final generated description")
    return DescriptionResponse(description=text)
