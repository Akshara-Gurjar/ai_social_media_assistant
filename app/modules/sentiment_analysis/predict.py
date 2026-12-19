
import joblib

from pathlib import Path

from app.modules.sentiment_analysis.preprocessing import preprocess_text


BASE_DIR = Path(__file__).resolve().parents[3]
MODEL_PATH = BASE_DIR / "artifacts" / "sentiment_model.pkl"


def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Sentiment model not found. Train the model first."
        )

    return joblib.load(MODEL_PATH)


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
