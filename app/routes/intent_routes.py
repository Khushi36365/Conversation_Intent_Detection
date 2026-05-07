from fastapi import APIRouter, HTTPException

from app.models.request_models import ConversationRequest
from app.models.response_models import APIResponse

from app.services.intent_service import process_conversation
from app.core.exceptions import ConversationValidationError

router = APIRouter()


@router.get("/")
async def home():

    return {
        "message": (
            "AI Conversational Intent "
            "Detection API Running"
        )
    }


@router.post(
    "/detect-intent",
    response_model=APIResponse
)
async def detect_intent(
    request: ConversationRequest
):

    try:

        result = process_conversation(
            request.conversation
        )

        return APIResponse(
            success=True,
            message="Intent detected successfully",
            data=result
        )

    except ConversationValidationError as e:

        return APIResponse(
            success=False,
            message="Validation failed",
            error=e.message
        )

    except Exception as e:

        return APIResponse(
            success=False,
            message="Internal server error",
            error=str(e)
        )