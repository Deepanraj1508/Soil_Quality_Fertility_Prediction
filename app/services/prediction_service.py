import pickle
import pandas as pd
import numpy as np
import os
import logging

class SoilClassifier:
    def __init__(self, model_path: str):
        self.model_path = model_path
        self.model = None
        self.categories = ["Less Fertile", "Fertile", "Highly Fertile"]
        self._load_model()

    def _load_model(self):
        try:
            if os.path.exists(self.model_path):
                with open(self.model_path, 'rb') as file:
                    self.model = pickle.load(file)
                logging.info(f"Model loaded successfully from {self.model_path}")
            else:
                logging.error(f"Model file not found at {self.model_path}")
        except Exception as e:
            logging.error(f"Error loading model: {str(e)}")

    def predict_fertility(self, features_dict: dict):
        if self.model is None:
            raise Exception("Model not loaded")
        
        # Convert dict to DataFrame (the model expects same feature order as training)
        df = pd.DataFrame([features_dict])
        
        # Ensure columns are in the correct order if necessary
        # The notebook used: N, P, K, ph, ec, oc, S, zn, fe, cu, Mn, B
        columns = ['N', 'P', 'K', 'ph', 'ec', 'oc', 'S', 'zn', 'fe', 'cu', 'Mn', 'B']
        df = df[columns]
        
        # Apply log transformation (consistent with training)
        df = df.apply(lambda x: np.log10(x) if np.issubdtype(x.dtype, np.number) else x)
        
        prediction = self.model.predict(df)[0]
        label = self.categories[prediction]
        
        return int(prediction), label
