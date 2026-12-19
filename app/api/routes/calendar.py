
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.modules.content_calendar.schemas import CalendarRequest
from app.modules.content_calendar.service import create_calendar
from app.database.connection import get_db
from app.database.repository import (
    get_all_calendars,
    get_calendar_by_id
)


router = APIRouter(
    prefix="/api/calendar",
    tags=["Content Calendar"]
)


@router.post("/generate")
def generate_calendar(request: CalendarRequest):

    try:
        return create_calendar(request.model_dump())

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Calendar generation failed: {error}"
        )


@router.get("/history")
def calendar_history(db: Session = Depends(get_db)):

    calendars = get_all_calendars(db)

    return {
        "success": True,
        "total_calendars": len(calendars),
        "data": [
            {
                "id": item.id,
                "business_name": item.business_name,
                "platform": item.platform,
                "marketing_goal": item.marketing_goal,
                "start_date": item.start_date,
                "end_date": item.end_date,
                "created_at": item.created_at
            }
            for item in calendars
        ]
    }


@router.get("/history/{calendar_id}")
def calendar_history_details(
    calendar_id: int,
    db: Session = Depends(get_db)
):

    calendar = get_calendar_by_id(db, calendar_id)

    if not calendar:
        raise HTTPException(
            status_code=404,
            detail="Calendar not found"
        )

    return {
        "success": True,
        "data": {
            "id": calendar.id,
            "business_name": calendar.business_name,
            "business_description": calendar.business_description,
            "target_audience": calendar.target_audience,
            "platform": calendar.platform,
            "marketing_goal": calendar.marketing_goal,
            "start_date": calendar.start_date,
            "end_date": calendar.end_date,
            "posting_frequency": calendar.posting_frequency,
            "brand_tone": calendar.brand_tone,
            "optional_focus": calendar.optional_focus,
            "generated_calendar": calendar.generated_calendar,
            "created_at": calendar.created_at
        }
    }
