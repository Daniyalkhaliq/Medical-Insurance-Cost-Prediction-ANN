from flask import Flask, render_template, request
import os
import tensorflow as tf
import pandas as pd
import joblib

app = Flask(__name__)

model = tf.keras.models.load_model("ann_model.keras")
scaler = joblib.load("scaler.pkl")
feature_columns = joblib.load("feature_columns.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        age = float(request.form["age"])
        sex = request.form["sex"]
        bmi = float(request.form["bmi"])
        children = float(request.form["children"])
        smoker = request.form["smoker"]
        region = request.form["region"]

        if age <= 0 or bmi <= 0 or children < 0:
            return render_template("index.html", error="Please enter valid values.")

        if age > 120:
            return render_template("index.html", error="Age must not exceed 120.")

        input_data = pd.DataFrame([{
            "age": age,
            "sex": sex,
            "bmi": bmi,
            "children": children,
            "smoker": smoker,
            "region": region
        }])

        input_data = pd.get_dummies(input_data)
        input_data = input_data.reindex(columns=feature_columns, fill_value=0)

        input_scaled = scaler.transform(input_data)

        prediction = model.predict(input_scaled, verbose=0)

        result = round(float(prediction[0][0]), 2)

        return render_template("index.html", prediction=result)

    except Exception:
        return render_template("index.html", error="Please enter valid information.")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 7860)), debug=False)