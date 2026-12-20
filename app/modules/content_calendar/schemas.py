
from datetime import date
from pydantic import BaseModel, Field, model_validator

class CalendarRequest(BaseModel):

    business_name: str = Field(min_length=2, max_length=150)
    business_description: str = Field(min_length=10)
    target_audience: str = Field(min_length=3)

    platform: str
    marketing_goal: str

    start_date: date
    end_date: date

    posting_frequency: str
    brand_tone: str

    optional_focus: str | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if self.end_date < self.start_date:
            raise ValueError("End date must be after start date")
        return self

class CalendarPost(BaseModel):

    date: date
    topic: str
    format: str
    content_pillar: str
    objective: str
    cta: str

class CalendarResponse(BaseModel):

    business_name: str
    platform: str
    calendar: list[CalendarPost]
class CalendarSaveRequest(BaseModel):
    request: CalendarRequest
    calendar: CalendarResponse
