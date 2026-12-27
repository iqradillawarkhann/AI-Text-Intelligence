
import pytest
import intelligence.summarizer as summarizer


def test_summary_generation(monkeypatch):

    def fake_pipeline(text, **kwargs):
        return [{"generated_text": "AI is transforming the world."}]

    monkeypatch.setattr(
        summarizer, "summarizer_pipeline", fake_pipeline
    )

    result = summarizer.summarize_text(
        "Artificial intelligence is transforming the modern world."
    )

    assert "summary" in result
    assert result["summary"] == "AI is transforming the world."


def test_summary_invalid_input():

    with pytest.raises(ValueError):
        summarizer.summarize_text("")


def test_summary_invalid_type():

    with pytest.raises(TypeError):
        summarizer.summarize_text(123)
