from pydantic import BaseModel, Field
from typing import List


class Message(BaseModel):

    speaker: str = Field(
        ...,
        min_length=1,
        description="Name of the speaker"
    )

    message: str = Field(
        ...,
        min_length=1,
        description="Message content"
    )


class ConversationRequest(BaseModel):

    conversation: List[Message] = Field(
        ...,
        min_length=1,
        description="List of conversation messages"
    )