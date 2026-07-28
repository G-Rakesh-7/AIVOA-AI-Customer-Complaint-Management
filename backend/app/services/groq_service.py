"""
The ONLY file that talks to the Groq API. Every LangGraph node calls
call_llm() instead of touching the Groq SDK directly — if the model or
provider ever changes, this is the one file to edit.
"""

import json
import logging
from groq import Groq
from app.config.settings import settings

logger = logging.getLogger(__name__)

client = Groq(api_key=settings.GROQ_API_KEY)


def call_llm(system_prompt: str, user_prompt: str) -> dict:
    """
    Sends one request to Groq and returns parsed JSON.

    Why temperature=0: extraction and classification need consistency,
    not creativity — the same complaint should produce the same fields
    every time.

    Why the defensive strip: models sometimes wrap JSON in ```json fences
    even when told not to; stripping those before parsing avoids silent
    JSONDecodeError failures downstream.
    """
    try:
        response = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0,
        )
        raw = response.choices[0].message.content.strip()
        cleaned = (
            raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        )
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        logger.error(f"Groq returned invalid JSON: {raw!r} — {e}")
        raise ValueError(f"AI model returned invalid JSON: {e}")
    except Exception as e:
        logger.error(f"Groq API call failed: {e}")
        raise
