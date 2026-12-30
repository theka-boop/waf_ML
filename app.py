"""ML Inference Service WAF (Flask). Sumber: Lampiran E skripsi."""
import html
import re
import urllib.parse

import joblib
from flask import Flask, jsonify, request

app = Flask(__name__)

model = joblib.load("random_forest_model_v6.pkl")
tfidf = joblib.load("tfidf_vectorizer_v6.pkl")

# Label serangan: confidence >= 50% -> BLOCK, di bawah itu -> WARNING
BLOCK_THRESHOLD = 50.0


def preprocess_text(text):
    text = str(text)
    text = text.lower()
    text = urllib.parse.unquote(text)
    text = html.unescape(text)
    text = text.replace("\t", " [tab] ")
    text = text.encode("ascii", "ignore").decode()
    text = re.sub(r"([<>=\'\"/().%;#\[\]])", r" \1 ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


@app.route("/")
def home():
    return "ML WAF SERVER ACTIVE"


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        clean_payload = preprocess_text(data.get("payload", ""))
        vector = tfidf.transform([clean_payload])
        prediction = model.predict(vector)[0]
        confidence = model.predict_proba(vector).max() * 100

        if prediction == "normal":
            status = "ALLOW"
        elif confidence >= BLOCK_THRESHOLD:
            status = "BLOCK"
        else:
            status = "WARNING"

        return jsonify({
            "status": status,
            "prediction": prediction,
            "confidence": round(confidence, 2),
        })
    except Exception as e:
        return jsonify({"status": "ERROR", "message": str(e)})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
