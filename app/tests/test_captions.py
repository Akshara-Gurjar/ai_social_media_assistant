
import pytest
from pydantic import ValidationError

from app.modules.caption_generator.schemas import CaptionRequest

def test_caption_request_valid_data():

    data = CaptionRequest(
        platform="Instagram",
        topic="New coffee menu launch",
        brand_tone="Friendly",
        target_audience="College students",
        keywords="coffee, cafe"
    )

    assert data.platform == "Instagram"
    assert data.topic == "New coffee menu launch"

def test_caption_rejects_short_topic():

    with pytest.raises(ValidationError):

        CaptionRequest(
            platform="Instagram",
            topic="Hi",
            brand_tone="Friendly",
            target_audience="Students"
        )