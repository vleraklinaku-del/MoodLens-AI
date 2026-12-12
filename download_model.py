
from transformers import pipeline

# Hugging Face emotion classification model
MODEL = "bhadresh-savani/distilbert-base-uncased-emotion"

# Download and cache the model for CPU usage
classifier = pipeline(
    "text-classification",
    model=MODEL,
    device=-1
)

print("MoodLens AI model downloaded successfully.")
