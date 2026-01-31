from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class NewsInput(BaseModel):
    text: str

@app.post("/predict")
async def predict_news(news: NewsInput):
    # Dummy response (Replace with actual ML model)
    prediction = "REAL" if "truth" in news.text.lower() else "FAKE"
    confidence = 0.95 if prediction == "REAL" else 0.85
    return {"prediction": prediction, "confidence": confidence}
