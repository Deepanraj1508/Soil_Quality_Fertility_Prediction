import requests
import json

def test_health():
    try:
        response = requests.get("http://localhost:8000/health")
        print(f"Health Check: {response.json()}")
    except Exception as e:
        print(f"Health Check Failed: {e}")

def test_prediction():
    payload = {
        "N": 138, "P": 8.6, "K": 560, "ph": 7.46, "ec": 0.62, 
        "oc": 0.70, "S": 5.9, "zn": 0.24, "fe": 0.31, "cu": 0.77, 
        "Mn": 8.71, "B": 0.11
    }
    try:
        response = requests.post("http://localhost:8000/predict", json=payload)
        print(f"Prediction Result: {response.json()}")
    except Exception as e:
        print(f"Prediction Request Failed: {e}")

if __name__ == "__main__":
    print("Testing Soil Fertility API...")
    test_health()
    test_prediction()
