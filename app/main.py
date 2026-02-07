from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.models.schemas import SoilFeatures, PredictionResponse
from app.services.prediction_service import SoilClassifier
import os

app = FastAPI(title="Soil Fertility Prediction API")

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# Initialize Classifier
MODEL_PATH = "models/soil_fertility_model.pkl"
classifier = SoilClassifier(MODEL_PATH)

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict", response_model=PredictionResponse)
async def predict(features: SoilFeatures):
    try:
        prediction, label = classifier.predict_fertility(features.dict())
        return PredictionResponse(prediction=prediction, label=label)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model_loaded": classifier.model is not None}
