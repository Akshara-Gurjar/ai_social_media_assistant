
import time

from google import genai
from google.genai import types
from app.config import settings

client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions(timeout=30000)
)

def generate_ai_content(prompt: str) -> str:

    max_retries = 3

    for attempt in range(max_retries + 1):

        try:
            response = client.models.generate_content(
                model=settings.GEMINI_MODEL,
                contents=prompt
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response")

            return response.text

        except Exception as error:

            status_code = (
                getattr(error, "code", None)
                or getattr(error, "status_code", None)
            )

            error_message = str(error).lower()

            temporary_error = (
                status_code in [429, 500, 502, 503, 504]
                or any(code in error_message for code in [
                    "429", "500", "502", "503", "504",
                    "unavailable", "resource_exhausted",
                    "high demand"
                ])
            )

            if not temporary_error or attempt == max_retries:
                raise

            wait_time = 2 ** (attempt + 1)

            import logging
            logging.getLogger(__name__).warning(
                "Gemini temporarily unavailable; retrying in %s seconds", wait_time
            )

            time.sleep(wait_time)

    raise RuntimeError("Gemini API failed after multiple retries.")