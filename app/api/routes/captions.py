
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.repository import (
    save_caption_draft,
    get_all_caption_drafts
)

from app.modules.caption_generator.schemas import (
    CaptionRequest,
    CaptionSaveRequest
)

from app.modules.caption_generator.service import generate_caption

router = APIRouter(
    prefix="/api/captions",
    tags=["AI Caption Generator"]
)

@router.post("/generate")
def create_caption(request: CaptionRequest):
    try:
        return generate_caption(request.model_dump())

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Caption generation failed: {error}"
        )

@router.post("/save")
def save_caption(
    request: CaptionSaveRequest,
    db: Session = Depends(get_db)
):
    try:
        saved_caption = save_caption_draft(
            db,
            request.model_dump()
        )

        return {
            "success": True,
            "message": "Caption saved successfully!",
            "caption_id": saved_caption.id
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Caption saving failed: {error}"
        )

@router.get("/history")
def caption_history(db: Session = Depends(get_db)):
    try:
        captions = get_all_caption_drafts(db)

        return {
            "success": True,
            "total": len(captions),
            "data": [
                {
                    "id": item.id,
                    "platform": item.platform,
                    "topic": item.topic,
                    "brand_tone": item.brand_tone,
                    "target_audience": item.target_audience,
                    "marketing_goal": item.marketing_goal,
                    "caption": item.caption,
                    "hashtags": item.hashtags,
                    "created_at": (
                        item.created_at.isoformat()
                        if item.created_at else None
                    )
                }
                for item in captions
            ]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Caption history failed: {error}"
        )