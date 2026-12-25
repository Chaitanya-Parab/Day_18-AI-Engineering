
import os

from google import genai

from chains import PROMPT_TEXT


def explain_topic_direct(topic, level):
    """Generate an explanation using the direct Gemini API."""

    client = genai.Client(
        api_key=os.getenv("GOOGLE_API_KEY")
    )

    prompt = PROMPT_TEXT.format(
        topic=topic,
        level=level,
    )

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents=prompt,
    )

    return response.text
