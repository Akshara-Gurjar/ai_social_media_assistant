import json
import re

from app.core.llm_client import generate_ai_content
from app.core.prompts import calendar_prompt
from app.modules.content_calendar.schemas import CalendarResponse
from app.database.connection import SessionLocal
from app.database.models import ContentCalendar


def create_calendar(data: dict):
    """Generate and validate a calendar without persisting it."""
    prompt = calendar_prompt(data)
    ai_response = generate_ai_content(prompt)
    ai_response = re.sub(
        r"^```(?:json)?\s*|\s*```$", "", ai_response.strip(), flags=re.IGNORECASE
    )
    try:
        result = CalendarResponse.model_validate(json.loads(ai_response))
    except (json.JSONDecodeError, ValueError) as error:
        raise ValueError("AI returned an invalid calendar format. Please generate again.") from error
    return result.model_dump(mode="json")


def save_calendar(data: dict, calendar_data: dict):
    """Persist the user-reviewed calendar in MySQL."""
    validated = CalendarResponse.model_validate(calendar_data)
    db = SessionLocal()
    try:
        record = ContentCalendar(
            business_name=data["business_name"],
            business_description=data["business_description"],
            target_audience=data["target_audience"],
            platform=data["platform"],
            marketing_goal=data["marketing_goal"],
            start_date=data["start_date"],
            end_date=data["end_date"],
            posting_frequency=data["posting_frequency"],
            brand_tone=data["brand_tone"],
            optional_focus=data.get("optional_focus"),
            generated_calendar=validated.model_dump(mode="json")["calendar"],
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return {"success": True, "message": "Reviewed calendar saved successfully.", "calendar_id": record.id}
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
