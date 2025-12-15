
from flask import Flask, request, jsonify
import pickle
from preprocessing import preprocess_input

with open("../model/churn_model.pkl", "rb") as f:
    model = pickle.load(f)

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Churn Prediction API Running"}

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    X = preprocess_input(data)
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0][1] * 100
    return jsonify({"churn": int(pred), "probability": round(prob, 2)})

if __name__ == "__main__":
    app.run(debug=True)
