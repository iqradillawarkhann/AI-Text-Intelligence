
from transformers import pipeline
from intelligence.validation import validate_text

summarizer_pipeline = None


def summarize_text(text: str) -> dict:
    """Generate a summary of valid input text."""

    global summarizer_pipeline

    text = validate_text(text)

    if summarizer_pipeline is None:
        summarizer_pipeline = pipeline(
            "text2text-generation",
            model="google/flan-t5-small",
            model_kwargs={"use_safetensors": True}
        )

    prompt = "Summarize the following text in a concise way: " + text

    result = summarizer_pipeline(
        prompt,
        max_new_tokens=100,
        do_sample=False,
        truncation=True
    )

    return {
        "summary": result[0]["generated_text"]
    }
