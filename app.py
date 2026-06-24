import pickle
import numpy as np
from flask import Flask, request, jsonify
app = Flask(__name__)
with open("model.pkl", "rb") as f:
    saved = pickle.load(f)
model          = saved["model"]
label_encoders = saved["label_encoders"]
FEATURES       = saved["features"]
R2_SCORE       = saved["r2_score"]
MAE            = saved["mae"] #kitne dour ha prediction actual values se 
print(f"\nModel loaded successfully\nR² Score: {R2_SCORE}%\nMAE: PKR {MAE:,.0f}\n")
@app.route("/")
def home():
    return jsonify({
        "message" : "Car Price Prediction API is running!",
        "routes"  : {
            "GET  /accuracy"  : "Get model accuracy",
            "POST /predict"   : "Predict car price"
        }
    })
@app.route("/accuracy", methods=["GET"])
def accuracy():
    return jsonify({
        "r2_score_percent" : R2_SCORE,
        "mae_pkr"          : MAE,
        "note"             : "R² score: higher is better (max 100%). MAE = average error in PKR."
    })
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    manufacturer_encoded = label_encoders["manufacturer"].transform(
        [data["manufacturer"]]
    )[0]
    transmission_encoded = label_encoders["Transmission"].transform(
        [data["Transmission"]]
    )[0]
    features = np.array([[
        manufacturer_encoded,
        float(data["modelDate"]),
        float(data["Engine_CC"]),
        float(data["Mileage_KM"]),
        transmission_encoded
    ]])
    predicted_price = model.predict(features)[0]
    return jsonify({
        "input"           : data,
        "predicted_price": "PKR " + str(predicted_price),
        "price_raw"       : round(predicted_price, 2)
    })
@app.route("/manufacturers", methods=["GET"])
def manufacturers():
    names = list(label_encoders["manufacturer"].classes_)
    return jsonify({"manufacturers": names})
if __name__ == "__main__":
    print("Flask API on http://127.0.0.1:5000\n")
    app.run(debug=True, port=5000)
