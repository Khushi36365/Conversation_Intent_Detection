from pydantic import BaseModel, Field


class PurchaseIntentAnalysis(BaseModel):

    purchase_intent: bool

    intent_strength: str

    customer_stage: str

    confidence: float = Field(
        ...,
        ge=0,
        le=1
    )

    reasoning: str