from fastapi import FastAPI

app = FastAPI(title="AlphaBaccaratX Prediction API")

@app.get("/predict")
async def predict():
    return {"prediction": "Banker", "confidence": "High"}
