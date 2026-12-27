
import pytest
import intelligence.sentiment as sentiment


def test_positive_sentiment(monkeypatch):

    def fake_pipeline(text):
        return [{"label": "POSITIVE", "score": 0.99}]

    monkeypatch.setattr(
        sentiment, "sentiment_pipeline", fake_pipeline
    )

    result = sentiment.analyze_sentiment("I love this project")

    assert result["sentiment"] == "POSITIVE"
    assert result["confidence"] == 0.99


def test_negative_sentiment(monkeypatch):

    def fake_pipeline(text):
        return [{"label": "NEGATIVE", "score": 0.95}]

    monkeypatch.setattr(
        sentiment, "sentiment_pipeline", fake_pipeline
    )

    result = sentiment.analyze_sentiment("I hate this experience")

    assert result["sentiment"] == "NEGATIVE"


def test_sentiment_invalid_input():

    with pytest.raises(ValueError):
        sentiment.analyze_sentiment("")


def test_sentiment_invalid_type():

    with pytest.raises(TypeError):
        sentiment.analyze_sentiment(123)
