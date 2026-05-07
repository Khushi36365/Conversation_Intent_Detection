from groq import Groq

from app.config.settings import settings


client = Groq(
    api_key=settings.GROQ_API_KEY
)


def get_intent_from_llm(prompt: str):

    response = client.chat.completions.create(

        model=settings.MODEL_NAME,

        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI "
                    "intent reasoning engine."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0,

        response_format={
            "type": "json_object"
        }
    )

    return response.choices[0].message.content