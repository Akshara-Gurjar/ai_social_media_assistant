
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import SentimentResult

from app.modules.sentiment_analysis.schemas import (
    SentimentRequest,
    SentimentBatchRequest
)

from app.modules.sentiment_analysis.predict import predict_sentiment

router = APIRouter(
    prefix="/api/sentiment",
    tags=["AI Sentiment Analysis"]
)


@router.post("/predict")
def analyze_sentiment(
    request: SentimentRequest,
    db: Session = Depends(get_db)
):
    try:
        result = predict_sentiment(request.text)

        record = SentimentResult(
            text=result["text"],
            sentiment=result["sentiment"],
            confidence=result["confidence"]
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return {
            "success": True,
            "message": "Sentiment analyzed and saved successfully!",
            "data": {
                **result,
                "id": record.id
            }
        }

    except ValueError as error:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(error))


@router.post("/predict/batch")
def analyze_batch_sentiment(
    request: SentimentBatchRequest,
    db: Session = Depends(get_db)
):
    try:
        results = [
            predict_sentiment(comment)
            for comment in request.comments
        ]

        records = [
            SentimentResult(
                text=item["text"],
                sentiment=item["sentiment"],
                confidence=item["confidence"]
            )
            for item in results
        ]

        db.add_all(records)
        db.commit()

        for record in records:
            db.refresh(record)

        return {
            "success": True,
            "message": "Batch analysis completed and saved!",
            "data": {
                "total_comments": len(records),
                "positive": sum(r.sentiment == "positive" for r in records),
                "negative": sum(r.sentiment == "negative" for r in records),
                "neutral": sum(r.sentiment == "neutral" for r in records),
                "results": [
                    {
                        "id": r.id,
                        "text": r.text,
                        "sentiment": r.sentiment,
                        "confidence": r.confidence
                    }
                    for r in records
                ]
            }
        }

    except ValueError as error:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/history")
def sentiment_history(db: Session = Depends(get_db)):
    try:
        records = (
            db.query(SentimentResult)
            .order_by(SentimentResult.id.desc())
            .all()
        )

        return {
            "success": True,
            "total": len(records),
            "data": [
                {
                    "id": r.id,
                    "text": r.text,
                    "sentiment": r.sentiment,
                    "confidence": r.confidence,
                    "created_at": (
                        r.created_at.isoformat()
                        if r.created_at else None
                    )
                }
                for r in records
            ]
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
