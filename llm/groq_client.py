from groq import Groq
from config.settings import settings
from app_logging.logger import get_logger

logger = get_logger("GroqClient")

client = Groq(api_key=settings.GROQ_API_KEY)

def generate(prompt: str, context: str = "") -> str:
    """
    Unified LLM generation function used by all agent tools.
    """

    try:
        messages = [
            {
                "role": "system",
                "content": "You are a helpful, professional AI assistant."
            },
            {
                "role": "user",
                "content": f"{prompt}\n\nContext:\n{context}"
            }
        ]

        response = client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=messages,
            temperature=0.3
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        logger.exception("Groq LLM call failed")
        return "An error occurred while generating the response."