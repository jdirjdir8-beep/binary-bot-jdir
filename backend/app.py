from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Binary Options Predictor MVP"}

@app.get("/predict")
def predict(symbol: str = "EURUSD"):
    # تنبؤ تجريبي
    import random
    prediction = random.choice(["UP", "DOWN"])
    probability = round(random.uniform(70, 90), 2)
    return {"symbol": symbol, "prediction": prediction, "probability": probability}
