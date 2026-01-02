from llm.groq_client import generate
from app_logging.logger import get_logger

logger = get_logger("Reflection")

def reflect(answer: str) -> str:
    """
    Self-reflection mechanism:
    Evaluates the quality, clarity, and confidence of the agent's answer.
    """

    try:
        prompt = """
Evaluate the following answer based on:
- Correctness
- Clarity
- Completeness

Respond in one short sentence with a confidence assessment.
"""
        reflection = generate(prompt, answer)
        return reflection

    except Exception:
        logger.exception("Reflection failed")
        return "Reflection could not be generated due to an internal error."