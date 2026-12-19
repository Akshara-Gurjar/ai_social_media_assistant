
from sqlalchemy.orm import Session

from app.database.models import ContentCalendar, CaptionDraft

# ==============================
# CONTENT CALENDAR REPOSITORY
# ==============================

def get_all_calendars(db: Session):

    return (
        db.query(ContentCalendar)
        .order_by(ContentCalendar.created_at.desc())
        .all()
    )

def get_calendar_by_id(db: Session, calendar_id: int):

    return (
        db.query(ContentCalendar)
        .filter(ContentCalendar.id == calendar_id)
        .first()
    )

# ==============================
# CAPTION DRAFT REPOSITORY
# ==============================

def save_caption_draft(db: Session, data: dict):

    record = CaptionDraft(
        platform=data["platform"],
        topic=data["topic"],
        brand_tone=data["brand_tone"],
        target_audience=data["target_audience"],
        marketing_goal=data["marketing_goal"],
        caption=data["caption"],
        hashtags=data["hashtags"]
    )

    try:
        db.add(record)
        db.commit()
        db.refresh(record)

        return record

    except Exception:
        db.rollback()
        raise

def get_all_caption_drafts(db: Session):

    return (
        db.query(CaptionDraft)
        .order_by(CaptionDraft.created_at.desc())
        .all()
    )

def get_caption_draft_by_id(db: Session, draft_id: int):

    return (
        db.query(CaptionDraft)
        .filter(CaptionDraft.id == draft_id)
        .first()
    )