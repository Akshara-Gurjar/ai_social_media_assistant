import logging
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.modules.content_calendar.schemas import CalendarRequest, CalendarSaveRequest
from app.modules.content_calendar.service import create_calendar, save_calendar
from app.database.connection import get_db
from app.database.repository import get_all_calendars, get_calendar_by_id

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/calendar", tags=["Content Calendar"])


@router.post("/generate")
def generate_calendar(request: CalendarRequest):
    try:
        result = create_calendar(request.model_dump())
        return {"success": True, "message": "Calendar generated. Review and edit it before saving.", "data": result}
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except Exception as error:
        logger.exception("Calendar generation failed")
        raise HTTPException(status_code=502, detail="Calendar generation failed. Please try again shortly.") from error


@router.post("/save")
def save_generated_calendar(payload: CalendarSaveRequest):
    try:
        return save_calendar(payload.request.model_dump(), payload.calendar.model_dump())
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except Exception as error:
        logger.exception("Saving reviewed calendar failed")
        raise HTTPException(status_code=500, detail="Could not save the calendar. Please try again.") from error


@router.get("/history")
def calendar_history(db: Session = Depends(get_db)):
    calendars = get_all_calendars(db)
    return {"success": True, "total_calendars": len(calendars), "data": [
        {"id": item.id, "business_name": item.business_name, "platform": item.platform,
         "marketing_goal": item.marketing_goal, "start_date": item.start_date,
         "end_date": item.end_date, "created_at": item.created_at} for item in calendars
    ]}


@router.get("/history/{calendar_id}")
def calendar_history_details(calendar_id: int, db: Session = Depends(get_db)):
    calendar = get_calendar_by_id(db, calendar_id)
    if not calendar:
        raise HTTPException(status_code=404, detail="Calendar not found")
    return {"success": True, "data": {
        "id": calendar.id, "business_name": calendar.business_name,
        "business_description": calendar.business_description, "target_audience": calendar.target_audience,
        "platform": calendar.platform, "marketing_goal": calendar.marketing_goal,
        "start_date": calendar.start_date, "end_date": calendar.end_date,
        "posting_frequency": calendar.posting_frequency, "brand_tone": calendar.brand_tone,
        "optional_focus": calendar.optional_focus, "generated_calendar": calendar.generated_calendar,
        "created_at": calendar.created_at
    }}
