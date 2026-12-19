
import pytest
from pydantic import ValidationError

from app.modules.sentiment_analysis.schemas import (
    SentimentRequest,
    SentimentBatchRequest
)

from app.modules.sentiment_analysis.preprocessing import preprocess_text

def test_sentiment_request_valid_data():

    data = SentimentRequest(
        text="I love this product!"
    )

    assert data.text == "I love this product!"

def test_sentiment_preprocessing():

    result = preprocess_text(
        "I LOVE this product! https://example.com"
    )

    assert result == "i love this product"

def test_batch_request_valid_data():

    data = SentimentBatchRequest(
        comments=[
            "Amazing product",
            "Very bad service"
        ]
    )

    assert len(data.comments) == 2

def test_batch_rejects_empty_comments():

    with pytest.raises(ValidationError):

        SentimentBatchRequest(comments=[])