from pydantic import BaseModel

class DescriptionRequest(BaseModel):
    productName: str
    tone: str
