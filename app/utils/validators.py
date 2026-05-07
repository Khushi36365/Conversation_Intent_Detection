def validate_conversation(conversation):

    if len(conversation) == 0:
        return False, "Conversation cannot be empty"

    for msg in conversation:

        if not msg.speaker.strip():
            return False, "Speaker name cannot be empty"

        if not msg.message.strip():
            return False, "Message cannot be empty"

        if len(msg.message.strip()) < 2:
            return False, "Message too short"

    return True, "Conversation valid"