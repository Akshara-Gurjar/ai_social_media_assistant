
import json
import re

from app.core.llm_client import generate_ai_content
from app.core.prompts import caption_prompt
from app.modules.caption_generator.schemas import CaptionResponse

def generate_caption(data: dict):

    # Create Gemini prompt
    prompt = caption_prompt(data)

    # Generate AI response
    ai_response = generate_ai_content(prompt)

    # Remove Markdown code fences
    ai_response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        ai_response.strip(),
        flags=re.IGNORECASE
    )

    # Parse JSON response
    parsed_response = json.loads(ai_response)

    # Validate response
    result = CaptionResponse.model_validate(parsed_response)

    # Verify requested variation count
    expected_count = data.get("variations", 3)

    if len(result.captions) != expected_count:
        raise ValueError(
            f"Expected {expected_count} captions, "
            f"but received {len(result.captions)}."
        )

    return {
        "success": True,
        "message": "AI captions generated successfully!",
        "total_variations": len(result.captions),
        "data": result.model_dump()
    }