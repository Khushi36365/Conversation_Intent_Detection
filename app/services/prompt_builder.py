from app.prompts.intent_prompt import SYSTEM_PROMPT


def build_prompt(conversation):

    formatted_conversation = ""

    for idx, msg in enumerate(conversation, start=1):

        formatted_conversation += (
            f"{idx}. "
            f"{msg['speaker']}: "
            f"{msg['message']}\n"
        )

    final_prompt = f"""
{SYSTEM_PROMPT}

Conversation History:
{formatted_conversation}

Analyze the conversation carefully and infer the most accurate intent.
"""

    return final_prompt