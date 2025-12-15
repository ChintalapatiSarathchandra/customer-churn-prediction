
import requests

url = "http://127.0.0.1:5000/predict"
payload = {
    "tenure": 5,
    "MonthlyCharges": 75,
    "TotalCharges": 350,
    "gender": 1,
    "SeniorCitizen": 0,
    "Partner": 0,
    "Dependents": 0,
    "PhoneService": 1,
    "MultipleLines": 0,
    "InternetService": 2,
    "OnlineSecurity": 0,
    "OnlineBackup": 1,
    "DeviceProtection": 1,
    "TechSupport": 0,
    "StreamingTV": 1,
    "StreamingMovies": 1,
    "Contract": 0,
    "PaperlessBilling": 1,
    "PaymentMethod": 2
}

print(requests.post(url, json=payload).json())
