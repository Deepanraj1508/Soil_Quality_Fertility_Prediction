# Soil Fertility Prediction Platform

A modern FastAPI application for analyzing soil nutrient data and predicting fertility levels using a Random Forest classifier.

## Features
- **FastAPI Backend**: Robust API for model inference.
- **Premium UI**: Responsive dashboard with glassmorphism and real-time feedback.
- **ML Model**: Pre-trained Random Forest model for fertility classification.

## Project Structure
```text
.
├── app/
│   ├── main.py            # FastAPI entry point
│   ├── models/            # Pydantic schemas
│   ├── services/          # Prediction logic
│   ├── static/            # CSS, JS, Images
│   └── templates/         # HTML templates
├── models/
│   └── soil_fertility_model.pkl  # Trained model file
├── tests/                 # Verification scripts
├── requirements.txt       # Dependencies
├── run.py                 # App runner
└── README.md              # Documentation
```

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   python run.py
   ```

3. **Access the Dashboard**:
   Open `http://localhost:8000` in your web browser.

## API Usage

### Health Check
`GET /health`

### Prediction
`POST /predict`

**Request Body**:
```json
{
    "N": 138,
    "P": 8.6,
    "K": 560,
    "ph": 7.46,
    "ec": 0.62,
    "oc": 0.70,
    "S": 5.9,
    "zn": 0.24,
    "fe": 0.31,
    "cu": 0.77,
    "Mn": 8.71,
    "B": 0.11
}
```
