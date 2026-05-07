from app.models.ai_response_models import (
    PurchaseIntentAnalysis
)


def validate_ai_response(data):

    try:

        validated_response = (
            PurchaseIntentAnalysis(**data)
        )

        return validated_response.model_dump()

    except Exception:

        return None