import os
import gradio as gr

from intelligence.sentiment import analyze_sentiment
from intelligence.summarizer import summarize_text


def sentiment_interface(text):
    try:
        result = analyze_sentiment(text)

        return (
            result["sentiment"],
            f'{result["confidence"] * 100:.2f}%'
        )

    except Exception as error:
        return f"Error: {error}", "N/A"


def summarization_interface(text):
    try:
        result = summarize_text(text)
        return result["summary"]

    except Exception as error:
        return f"Error: {error}"


with gr.Blocks(title="AI Text Intelligence System") as app:

    gr.Markdown(
        """
        # AI Text Intelligence System

        ### Analyze sentiment and generate intelligent text summaries.

        """
    )

    with gr.Tab("Sentiment Analysis"):

        sentiment_input = gr.Textbox(
            label="Enter Your Text",
            placeholder="Write something here...",
            lines=5
        )

        sentiment_button = gr.Button(
            "Analyze Sentiment",
            variant="primary"
        )

        sentiment_output = gr.Textbox(
            label="Predicted Sentiment"
        )

        confidence_output = gr.Textbox(
            label="Confidence Score"
        )

        sentiment_button.click(
            fn=sentiment_interface,
            inputs=sentiment_input,
            outputs=[sentiment_output, confidence_output]
        )

    with gr.Tab("Text Summarization"):

        summary_input = gr.Textbox(
            label="Enter Your Text",
            placeholder="Paste a paragraph here...",
            lines=8
        )

        summary_button = gr.Button(
            "Generate Summary",
            variant="primary"
        )

        summary_output = gr.Textbox(
            label="Generated Summary",
            lines=5
        )

        summary_button.click(
            fn=summarization_interface,
            inputs=summary_input,
            outputs=summary_output
        )


if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
