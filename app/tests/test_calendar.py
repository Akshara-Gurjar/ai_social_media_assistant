
from datetime import date

import pytest
from pydantic import ValidationError

from app.modules.content_calendar.schemas import CalendarRequest

def test_calendar_request_valid_data():

    data = CalendarRequest(
        business_name="TechZone Jaipur",
        business_description="Mobile and electronics store",
        target_audience="College students",
        platform="Instagram",
        marketing_goal="Brand Awareness",
        start_date=date(2026, 12, 18),
        end_date=date(2026, 12, 20),
        posting_frequency="Daily",
        brand_tone="Professional"
    )

    assert data.business_name == "TechZone Jaipur"
    assert data.platform == "Instagram"

def test_calendar_rejects_invalid_dates():

    with pytest.raises(ValidationError):

        CalendarRequest(
            business_name="TechZone Jaipur",
            business_description="Mobile and electronics store",
            target_audience="College students",
            platform="Instagram",
            marketing_goal="Brand Awareness",
            start_date=date(2026, 12, 20),
            end_date=date(2026, 12, 18),
            posting_frequency="Daily",
            brand_tone="Professional"
        )