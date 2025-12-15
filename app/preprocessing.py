
import pickle
import numpy as np

with open("../model/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

FEATURES = [
    'tenure','MonthlyCharges','TotalCharges','gender','SeniorCitizen','Partner',
    'Dependents','PhoneService','MultipleLines','InternetService','OnlineSecurity',
    'OnlineBackup','DeviceProtection','TechSupport','StreamingTV','StreamingMovies',
    'Contract','PaperlessBilling','PaymentMethod'
]

def preprocess_input(data):
    arr = np.array([data[f] for f in FEATURES]).reshape(1, -1)
    return scaler.transform(arr)
