
from transformers import pipeline
from intelligence.validation import validate_text

sentiment_pipeline = None


def analyze_sentiment(text: str) -> dict:
    """Analyze the sentiment of valid input text."""

    global sentiment_pipeline

    text = validate_text(text)

    if sentiment_pipeline is None:
        sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
        )

    result = sentiment_pipeline(text)

    return {
        "sentiment": result[0]["label"],
        "confidence": round(result[0]["score"], 4)
    }
