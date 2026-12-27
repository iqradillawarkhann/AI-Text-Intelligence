
from intelligence.sentiment import analyze_sentiment

text = "I absolutely love this application!"

result = analyze_sentiment(text)

print("Input:", text)
print("Sentiment:", result["sentiment"])
print("Confidence:", result["confidence"])
