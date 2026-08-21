import joblib
import os

BASE_DIR = os.path.dirname(__file__)
MODEL_DIR = os.path.join(BASE_DIR, "..", "models")

# Load models
classifier = joblib.load(os.path.join(MODEL_DIR, "xgb_classifier.pkl"))
regressor = joblib.load(os.path.join(MODEL_DIR, "xgb_regressor.pkl"))

# Load encoders
label_encoders = joblib.load(
    os.path.join(MODEL_DIR, "label_encoders.pkl")
)

# Load scaler
scaler = joblib.load(os.path.join(MODEL_DIR, "scaler_reg.pkl"))