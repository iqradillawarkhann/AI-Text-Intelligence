---
title: AI Text Intelligence System
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
pinned: false
---

# AI Text Intelligence System

An interactive AI-powered application that analyzes text sentiment and generates concise summaries using pretrained Hugging Face Transformer models.

## Features

### 1. Sentiment Analysis
- Classifies input text as POSITIVE or NEGATIVE.
- Displays the prediction confidence score.
- Uses a pretrained DistilBERT model.

### 2. Text Summarization
- Generates concise summaries from longer text.
- Uses the pretrained FLAN-T5 Small model.

## Technologies Used

- Python 3.11
- Hugging Face Transformers
- Gradio
- PyTorch
- Pytest

## Project Structure

```text
AI-Text-Intelligence/
├── intelligence/
│   ├── sentiment.py
│   ├── summarizer.py
│   └── validation.py
├── tests/
│   ├── test_sentiment.py
│   ├── test_summarizer.py
│   └── test_validation.py
├── app.py
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal.

## Run Unit Tests

```bash
python -m pytest tests -v
```

## Testing

The project includes 14 unit tests covering input validation, sentiment logic, and summarization logic. Mock model outputs are used in unit tests to test application behavior independently of model inference.

## AI Models

- Sentiment: `distilbert/distilbert-base-uncased-finetuned-sst-2-english`
- Summarization: `google/flan-t5-small`

## Future Improvements

- Multilingual text support.
- More advanced text classification.
- Improved user interface.
- Additional NLP features and model options.

## Author

Software Engineering Student | AI & Software Development Project