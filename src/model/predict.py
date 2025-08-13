import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_PATH = os.path.join(BASE_DIR, "models", "mood_classifier.pkl")

try:
    model = joblib.load(MODEL_PATH)
except FileNotFoundError:
    model = None
    print(f"Model not found at {MODEL_PATH}")

def predict_mood(features: dict):
    if model is None:
        print("Model not loaded.")
        return None
    try:
        feature_values = list(features.values())
        prediction = model.predict([feature_values])
        return prediction[0]
    
    except Exception as e:
        print(f"Prediction error: {e}")
        return None
