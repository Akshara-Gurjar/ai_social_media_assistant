
import re


def preprocess_text(text: str) -> str:

    if not isinstance(text, str):
        return ""

    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)

    # Remove HTML tags
    text = re.sub(r"<[^>]*>", " ", text)

    # Remove social media mentions
    text = re.sub(r"@\w+", " ", text)

    # Preserve hashtag words
    text = text.replace("#", "")

    # Expand common contractions
    contractions = {
        "can't": "cannot",
        "won't": "will not",
        "don't": "do not",
        "doesn't": "does not",
        "didn't": "did not",
        "isn't": "is not",
        "aren't": "are not",
        "wasn't": "was not",
        "weren't": "were not",
        "hasn't": "has not",
        "haven't": "have not",
        "hadn't": "had not",
        "shouldn't": "should not",
        "wouldn't": "would not",
        "couldn't": "could not",
        "mustn't": "must not",
        "mightn't": "might not",
        "needn't": "need not"
    }

    for contraction, replacement in contractions.items():
        text = text.replace(contraction, replacement)

    # Handle remaining n't contractions
    text = re.sub(r"n't\b", " not", text)

    # Keep only alphabetic characters and spaces
    text = re.sub(r"[^a-z\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text
