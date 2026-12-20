
import csv
import io
import traceback

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import SentimentResult

from app.modules.sentiment_analysis.schemas import (
    SentimentRequest,
    SentimentResponse,
    SentimentBatchRequest,
    SentimentBatchResponse
)

from app.modules.sentiment_analysis.predict import predict_sentiment


router = APIRouter(
    prefix="/api/sentiment",
    tags=["AI Sentiment Analysis"]
)


MAX_COMMENTS = 100
MAX_FILE_SIZE = 2 * 1024 * 1024


def save_result(result: dict, db: Session):
    """Save one sentiment prediction in the database."""

    record = SentimentResult(
        text=result["text"],
        sentiment=result["sentiment"],
        confidence=result["confidence"]
    )

    db.add(record)
    return record


def get_summary(results: list):
    """Calculate positive, negative and neutral counts."""

    positive = sum(
        1 for item in results
        if item["sentiment"].lower() == "positive"
    )

    negative = sum(
        1 for item in results
        if item["sentiment"].lower() == "negative"
    )

    neutral = sum(
        1 for item in results
        if item["sentiment"].lower() == "neutral"
    )

    return {
        "total_comments": len(results),
        "positive": positive,
        "negative": negative,
        "neutral": neutral,
        "results": results
    }


def parse_csv_comments(content: bytes):
    """Read comments from an uploaded CSV file."""

    try:
        decoded_content = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ValueError(
            "CSV must be saved using UTF-8 encoding."
        )

    reader = csv.DictReader(io.StringIO(decoded_content))

    if not reader.fieldnames:
        raise ValueError("CSV file is empty or has no header.")

    columns = {
        column.strip().lower(): column
        for column in reader.fieldnames
        if column
    }

    comment_column = (
        columns.get("comment")
        or columns.get("text")
    )

    if not comment_column:
        raise ValueError(
            "CSV must contain a 'comment' or 'text' column."
        )

    comments = []

    for row in reader:
        comment = (row.get(comment_column) or "").strip()

        if not comment:
            continue

        if len(comment) > 5000:
            raise ValueError(
                "Each comment must be under 5000 characters."
            )

        comments.append(comment)

        if len(comments) > MAX_COMMENTS:
            raise ValueError(
                f"Maximum {MAX_COMMENTS} comments are allowed."
            )

    if not comments:
        raise ValueError("No valid comments found in CSV.")

    return comments


@router.post("/predict", response_model=SentimentResponse)
def analyze_sentiment(
    request: SentimentRequest,
    db: Session = Depends(get_db)
):
    try:
        result = predict_sentiment(request.text)

        save_result(result, db)
        db.commit()

        return result

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        db.rollback()
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.post("/predict/batch", response_model=SentimentBatchResponse)
def analyze_batch_sentiment(
    request: SentimentBatchRequest,
    db: Session = Depends(get_db)
):
    try:
        results = []

        for comment in request.comments:

            if not comment.strip():
                continue

            result = predict_sentiment(comment)
            results.append(result)
            save_result(result, db)

        if not results:
            raise ValueError("No valid comments provided.")

        db.commit()

        return get_summary(results)

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        db.rollback()
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.post("/upload-csv", response_model=SentimentBatchResponse)
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    try:
        if not file.filename:
            raise HTTPException(
                status_code=400,
                detail="Please select a CSV file."
            )

        if not file.filename.lower().endswith(".csv"):
            raise HTTPException(
                status_code=400,
                detail="Only CSV files are allowed."
            )

        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded CSV file is empty."
            )

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail="CSV file size must be under 2 MB."
            )

        comments = parse_csv_comments(content)

        results = []

        for comment in comments:
            result = predict_sentiment(comment)

            results.append(result)
            save_result(result, db)

        db.commit()

        return get_summary(results)

    except HTTPException:
        db.rollback()
        raise

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        db.rollback()
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        await file.close()


@router.get("/history")
def sentiment_history(
    db: Session = Depends(get_db)
):
    try:
        records = (
            db.query(SentimentResult)
            .order_by(SentimentResult.created_at.desc())
            .all()
        )

        results = [
            {
                "id": record.id,
                "text": record.text,
                "sentiment": record.sentiment,
                "confidence": record.confidence,
                "created_at": (
                    record.created_at.isoformat()
                    if record.created_at else None
                )
            }
            for record in records
        ]

        return {
            "total_records": len(results),
            "results": results
        }

    except Exception as error:
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

