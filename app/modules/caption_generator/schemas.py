from pydantic import BaseModel, Field

class CaptionRequest(BaseModel):
    platform: str = Field(min_length=2, max_length=50)
    topic: str = Field(min_length=5, max_length=500)
    brand_tone: str = Field(min_length=2, max_length=100)
    target_audience: str = Field(min_length=3, max_length=200)
    marketing_goal: str = Field(default="Engagement")
    keywords: str | None = None
    variations: int = Field(default=3, ge=1, le=5)

class CaptionVariation(BaseModel):
    caption: str
    hashtags: list[str]

class CaptionResponse(BaseModel):
    platform: str
    captions: list[CaptionVariation]

class CaptionSaveRequest(BaseModel):
    platform: str
    topic: str
    brand_tone: str
    target_audience: str
    marketing_goal: str
    caption: str
    hashtags: list[str]