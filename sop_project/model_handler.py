import joblib
import numpy as np
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")

model = joblib.load(os.path.join(MODEL_DIR, "symptom_model.joblib"))
label_encoder = joblib.load(os.path.join(MODEL_DIR, "label_encoder.joblib"))
symptom_columns = joblib.load(os.path.join(MODEL_DIR, "symptom_columns.pkl"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z ]', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()

def predict_disease(user_input, top_n=3):
    user_input = clean_text(user_input)

    vector = np.zeros(len(symptom_columns))
    matched_symptoms = []

    for i, symptom in enumerate(symptom_columns):
        symptom_text = symptom.replace("_", " ")
        if symptom_text in user_input:
            vector[i] = 1
            matched_symptoms.append(symptom_text)

    if np.sum(vector) == 0:
        return {
            "error": "No recognizable symptoms found. Please enter more symptoms."
        }

    probabilities = model.predict_proba([vector])[0]
    top_indices = np.argsort(probabilities)[::-1][:top_n]

    predictions = []
    for idx in top_indices:
        predictions.append({
            "disease": label_encoder.inverse_transform([idx])[0],
            "confidence": round(probabilities[idx] * 100, 2)
        })

    return {
        "matched_symptoms": matched_symptoms,
        "predictions": predictions
    }
