from app.utils.validators import validate_conversation
from app.core.exceptions import ConversationValidationError

from app.services.prompt_builder import build_prompt
from app.services.openai_service import get_intent_from_llm

from app.utils.json_parser import extract_json
from app.utils.response_validator import validate_ai_response


def process_conversation(conversation):

    is_valid, message = validate_conversation(
        conversation
    )

    if not is_valid:
        raise ConversationValidationError(message)

    formatted_conversation = []

    for msg in conversation:

        formatted_conversation.append({
            "speaker": msg.speaker.strip(),
            "message": msg.message.strip()
        })

    prompt = build_prompt(
        formatted_conversation
    )

    llm_response = get_intent_from_llm(
        prompt
    )

    parsed_json = extract_json(
        llm_response
    )

    if not parsed_json:

        raise ConversationValidationError(
            "Failed to parse AI response"
        )

    validated_response = validate_ai_response(
        parsed_json
    )

    if not validated_response:

        raise ConversationValidationError(
            "Invalid AI response schema"
        )

    return validated_response