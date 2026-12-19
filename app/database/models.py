
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime,
    JSON,
    Float,
    func
)

from app.database.connection import Base


class ContentCalendar(Base):

    __tablename__ = "content_calendars"

    id = Column(Integer, primary_key=True, index=True)

    business_name = Column(String(150), nullable=False)
    business_description = Column(Text, nullable=False)
    target_audience = Column(Text, nullable=False)

    platform = Column(String(50), nullable=False)
    marketing_goal = Column(String(100), nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    posting_frequency = Column(String(50), nullable=False)

    brand_tone = Column(String(100), nullable=False)
    optional_focus = Column(Text, nullable=True)

    generated_calendar = Column(JSON, nullable=False)

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )


class CaptionDraft(Base):

    __tablename__ = "caption_drafts"

    id = Column(Integer, primary_key=True, index=True)

    platform = Column(String(50), nullable=False)
    topic = Column(Text, nullable=False)
    brand_tone = Column(String(100), nullable=False)
    target_audience = Column(Text, nullable=False)
    marketing_goal = Column(String(100), nullable=False)

    caption = Column(Text, nullable=False)
    hashtags = Column(JSON, nullable=False)

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )


class SentimentResult(Base):

    __tablename__ = "sentiment_results"

    id = Column(Integer, primary_key=True, index=True)

    text = Column(Text, nullable=False)
    sentiment = Column(String(20), nullable=False)
    confidence = Column(Float, nullable=False)

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )
