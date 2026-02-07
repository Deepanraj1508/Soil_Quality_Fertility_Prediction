from pydantic import BaseModel
from typing import List

class SoilFeatures(BaseModel):
    N: float
    P: float
    K: float
    ph: float
    ec: float
    oc: float
    S: float
    zn: float
    fe: float
    cu: float
    Mn: float
    B: float

class PredictionResponse(BaseModel):
    prediction: int
    label: str
    status: str = "success"
