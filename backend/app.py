from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request

HERE = Path(__file__).parent
app = Flask(__name__, static_folder=str(HERE.parent / "frontend"), static_url_path="")
model = joblib.load(HERE / "model.pkl")

LIMITS = {"age": (0, 80), "sibsp": (0, 8), "parch": (0, 6), "fare": (0, 513)}
CHOICES = {"pclass": ["1", "2", "3"], "sex": ["male", "female"], "embarked": ["S", "C", "Q"]}


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.post("/predict")
def predict():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Send the details as JSON."), 400

    row = {}
    for name, (low, high) in LIMITS.items():
        try:
            row[name] = float(data.get(name))
        except (TypeError, ValueError):
            return jsonify(error=f"Enter a number for {name}."), 400
        if not low <= row[name] <= high:
            return jsonify(error=f"{name} must be between {low} and {high}."), 400

    for name, options in CHOICES.items():
        if data.get(name) not in options:
            return jsonify(error=f"Choose a valid {name}."), 400
        row[name] = data[name]

    row["pclass"] = int(row["pclass"])
    row["alone"] = row["sibsp"] + row["parch"] == 0

    chance = float(model.predict_proba(pd.DataFrame([row]))[0][1])
    return jsonify(survived=chance >= 0.5, chance=round(chance * 100, 1))


if __name__ == "__main__":
    app.run(port=5001, debug=True)
