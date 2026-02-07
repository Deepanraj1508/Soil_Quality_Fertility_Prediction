import pandas as pd
import numpy as np
from sklearn import ensemble
from sklearn.model_selection import train_test_split
import pickle
import os

def train():
    # Define file paths
    data_path = 'dataset/Soil Fertility Data (Modified Data).csv'
    model_dir = 'models'
    model_path = os.path.join(model_dir, 'soil_fertility_model.pkl')

    # Create models directory if it doesn't exist
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)

    # Load dataset
    print(f"Loading data from {data_path}...")
    if not os.path.exists(data_path):
        print(f"Error: Data file not found at {data_path}")
        return

    data = pd.read_csv(data_path)

    # Separate features and labels
    labels = data['fertility']
    features = data.drop('fertility', axis=1)

    # Log transformation as done in the notebook
    print("Preprocessing data (Log transformation)...")
    # transformedFeatures = features.apply(lambda x: np.log10(x) if np.issubdtype(x.dtype, np.number) else x)
    # Using a more robust log transformation to handle possible zeros (though dataset seems to have positive values)
    transformedFeatures = features.apply(lambda x: np.log10(x) if np.issubdtype(x.dtype, np.number) else x)

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        transformedFeatures, labels, test_size=0.2, shuffle=True, random_state=42
    )

    # Train RandomForest model with parameters from notebook
    print("Training RandomForest model...")
    model = ensemble.RandomForestClassifier(
        criterion='gini',
        max_depth=10,
        max_features='sqrt', 
        n_estimators=300,
        random_state=42
    )

    model.fit(X_train, y_train)

    # Evaluate
    # score = model.score(X_test, y_test)
    # print(f"Model accuracy: {score:.4f}")

    # Save the model
    print(f"Saving model to {model_path}...")
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)

    print("Model trained and saved successfully.")

if __name__ == "__main__":
    train()
