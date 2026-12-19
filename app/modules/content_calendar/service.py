
import json
import re

from app.core.llm_client import generate_ai_content
from app.core.prompts import calendar_prompt
from app.modules.content_calendar.schemas import CalendarResponse
from app.database.connection import SessionLocal
from app.database.models import ContentCalendar

def create_calendar(data: dict):

    # Generate prompt
    prompt = calendar_prompt(data)

    # Get response from Gemini
    ai_response = generate_ai_content(prompt)

    # Remove Markdown code fences if present
    ai_response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        ai_response.strip(),
        flags=re.IGNORECASE
    )

    # Convert AI response into structured data
    result = CalendarResponse.model_validate(
        json.loads(ai_response)
    )

    # Save calendar in MySQL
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
            generated_calendar=result.model_dump(mode="json")["calendar"]
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return {
            "success": True,
            "message": "AI calendar generated and saved!",
            "calendar_id": record.id,
            "data": result.model_dump(mode="json")
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()