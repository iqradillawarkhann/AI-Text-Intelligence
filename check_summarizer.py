
from intelligence.summarizer import summarize_text

text = """
Artificial Intelligence is transforming the modern world.
It is used in healthcare, education, transportation, business,
and many other fields. AI systems can analyze large amounts
of data, recognize patterns, automate repetitive tasks, and
support decision-making. Machine learning and deep learning
are important branches of artificial intelligence.
"""

result = summarize_text(text)

print("Original Text:")
print(text)

print("\nGenerated Summary:")
print(result["summary"])
