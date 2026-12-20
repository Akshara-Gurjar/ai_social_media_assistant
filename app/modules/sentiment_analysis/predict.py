
import joblib
from pathlib import Path

from app.modules.sentiment_analysis.preprocessing import preprocess_text


# Project app directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Model location: app/artifacts/sentiment_model.pkl
MODEL_PATH = BASE_DIR / "artifacts" / "sentiment_model.pkl"

_model = None


def load_model():

    global _model

    if _model is None:

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Sentiment model not found at: {MODEL_PATH}"
            )

        _model = joblib.load(MODEL_PATH)

    return _model


def predict_sentiment(text: str):

    model = load_model()

    cleaned_text = preprocess_text(text)

    if not cleaned_text:
        raise ValueError("Please enter valid text.")

    prediction = model.predict([cleaned_text])[0]

    probabilities = model.predict_proba([cleaned_text])[0]

    confidence = float(max(probabilities))

    return {
        "text": text,
        "sentiment": str(prediction),
        "confidence": round(confidence, 4)
    }
