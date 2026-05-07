from app.models.ai_response_models import IntentAnalysis


def validate_ai_response(data):

    try:

        validated_response = IntentAnalysis(**data)

        return validated_response.model_dump()

    except Exception:

        return None