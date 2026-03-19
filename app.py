from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Root endpoint
@app.get("/")
def home():
    return {"message": "API is running"}

# Input schema
class InputData(BaseModel):
    text: str

# Prediction endpoint
@app.post("/predict")
def predict(data: InputData):
    text = data.text.lower()
    # Simple positive/negative logic
    positive_words = ["good", "great", "happy", "excellent", "love"]
    negative_words = ["bad", "sad", "terrible", "hate", "worst"]

    if any(word in text for word in positive_words):
        sentiment = "positive"
    elif any(word in text for word in negative_words):
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return {"text": data.text, "sentiment": sentiment}