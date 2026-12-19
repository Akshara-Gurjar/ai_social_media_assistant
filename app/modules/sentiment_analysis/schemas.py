
from pydantic import BaseModel, Field

class SentimentRequest(BaseModel):

    text: str = Field(
        min_length=2,
        max_length=5000
    )

class SentimentResponse(BaseModel):

    text: str
    sentiment: str
    confidence: float

class SentimentBatchRequest(BaseModel):

    comments: list[str] = Field(
        min_length=1,
        max_length=100
    )

class SentimentBatchResponse(BaseModel):

    total_comments: int
    positive: int
    negative: int
    neutral: int
    results: list[SentimentResponse]