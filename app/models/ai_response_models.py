from pydantic import BaseModel, Field


class IntentAnalysis(BaseModel):

    intent: str = Field(...)

    confidence: float = Field(
        ...,
        ge=0,
        le=1
    )

    emotion: str = Field(...)

    category: str = Field(...)