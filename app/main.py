
import logging

from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError

from app.config import settings
from app.database.connection import Base, engine, get_db
from app.database import models

from app.api.routes.calendar import router as calendar_router
from app.api.routes.captions import router as captions_router
from app.api.routes.sentiment import router as sentiment_router


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# FastAPI Application
app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0"
)


# Database Startup Connection
@app.on_event("startup")
def create_database_tables():
    try:
        Base.metadata.create_all(bind=engine)

        logger.info(
            "Database connected and tables verified successfully."
        )

    except SQLAlchemyError as error:
        logger.exception("Database startup connection failed.")

        raise RuntimeError(
            "Application startup failed: Unable to connect to the database."
        ) from error


# Static Files
app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

templates = Jinja2Templates(directory="app/templates")


# Register API Routers
app.include_router(calendar_router)
app.include_router(captions_router)
app.include_router(sentiment_router)


# Dashboard
@app.get("/")
def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"app_name": settings.APP_NAME}
    )


# Dashboard Statistics API
@app.get("/api/dashboard/stats")
def dashboard_stats(db: Session = Depends(get_db)):
    try:
        total_calendars = db.query(
            models.ContentCalendar
        ).count()

        total_captions = db.query(
            models.CaptionDraft
        ).count()

        total_sentiments = db.query(
            models.SentimentResult
        ).count()

        sentiment_counts = {
            "positive": 0,
            "negative": 0,
            "neutral": 0
        }

        results = (
            db.query(
                models.SentimentResult.sentiment,
                func.count(models.SentimentResult.id)
            )
            .group_by(models.SentimentResult.sentiment)
            .all()
        )

        for sentiment, count in results:
            label = sentiment.lower()

            if label in sentiment_counts:
                sentiment_counts[label] = count

        return {
            "success": True,
            "data": {
                "total_calendars": total_calendars,
                "total_captions": total_captions,
                "total_sentiments": total_sentiments,
                "total_activities": (
                    total_calendars
                    + total_captions
                    + total_sentiments
                ),
                "sentiment_counts": sentiment_counts
            }
        }

    except SQLAlchemyError:
        logger.exception("Dashboard database query failed.")

        raise


# Calendar Page
@app.get("/calendar")
def calendar_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="calendar.html",
        context={"app_name": settings.APP_NAME}
    )


# History Page
@app.get("/history")
def history_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={"app_name": settings.APP_NAME}
    )


# Captions Page
@app.get("/captions")
def captions_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="captions.html",
        context={"app_name": settings.APP_NAME}
    )


# Sentiment Analysis Page
@app.get("/sentiment")
def sentiment_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="sentiment.html",
        context={"app_name": settings.APP_NAME}
    )


# Health Check
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }
