from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel

app = FastAPI(title="ML Deployment API")

class PredictionRequest(BaseModel):
    features: list

@app.get("/")
def home():
    return {"message": "Model Deployment API is online."}

@app.post("/predict")
def predict(request: PredictionRequest):
    # Dummy prediction logic
    prediction = sum(request.features) / len(request.features)
    return {"prediction": prediction}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
