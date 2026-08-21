from flask import Flask, request, jsonify
import joblib
import urllib.parse
import html
import re

app = Flask(__name__)

# =========================================================
# LOAD MODEL & VECTORIZER
# =========================================================
model = joblib.load('random_forest_model_v6.pkl')
tfidf = joblib.load('tfidf_vectorizer_v6.pkl')

# =========================================================
# AMBANG BATAS CONFIDENCE (SKPL-F-06)
# =========================================================
# >= BLOCK_THRESHOLD           -> BLOCK (tolak & catat log + blokir IP)
# WARNING_THRESHOLD - BLOCK    -> WARNING (catat log saja, TIDAK diblokir)
# < WARNING_THRESHOLD          -> ALLOW (dianggap aman meski label bukan normal)
#
# Catatan: ambang ini bisa disesuaikan berdasarkan hasil observasi
# distribusi confidence pada data uji (lihat classification report
# di Bab IV). Nilai awal 80% dan 60% dipilih sebagai titik awal yang
# konservatif untuk memisahkan prediksi yang sangat yakin (BLOCK)
# dari yang agak ragu (WARNING).
BLOCK_THRESHOLD = 80.0
WARNING_THRESHOLD = 40.0

# =========================================================
# PREPROCESSING
# WAJIB SAMA DENGAN TRAINING
# =========================================================
def preprocess_text(text):
    text = str(text)
    text = text.lower()
    text = urllib.parse.unquote(text)
    text = html.unescape(text)
    text = text.replace('\t', ' [tab] ')
    text = text.encode("ascii", "ignore").decode()
    text = re.sub(r'([<>=\'\"/().%;#\[\]])', r' \1 ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# =========================================================
# HOME ROUTE
# =========================================================
@app.route('/')
def home():
    return "ML WAF SERVER ACTIVE"

# =========================================================
# PREDICT ROUTE
# =========================================================
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # =========================================
        # AMBIL JSON
        # =========================================
        data = request.get_json()
        payload = data.get("payload", "")

        print("\n============================")
        print("PAYLOAD ASLI:")
        print(payload)

        # =========================================
        # PREPROCESSING
        # =========================================
        clean_payload = preprocess_text(payload)
        print("\nSETELAH PREPROCESS:")
        print(clean_payload)

        # =========================================
        # TFIDF
        # =========================================
        vector = tfidf.transform([clean_payload])

        # =========================================
        # PREDIKSI
        # =========================================
        prediction = model.predict(vector)[0]
        confidence = model.predict_proba(vector).max() * 100

        print("\nPREDIKSI:")
        print(prediction)
        print("\nCONFIDENCE:")
        print(f"{confidence:.2f}%")

        # =========================================
        # DECISION (SKPL-F-06)
        # Kombinasi label DAN confidence score menentukan status:
        #   - label normal            -> selalu ALLOW
        #   - label serangan, conf tinggi (>= BLOCK_THRESHOLD)   -> BLOCK
        #   - label serangan, conf menengah (>= WARNING_THRESHOLD) -> WARNING
        #   - label serangan, conf rendah (< WARNING_THRESHOLD)  -> ALLOW
        #     (dianggap terlalu tidak yakin untuk ditindak, tapi
        #      tetap layak diketahui -> dicatat sebagai info di log
        #      oleh caller jika diperlukan)
        # =========================================
        if prediction == "normal":
            status = "ALLOW"
        elif confidence >= BLOCK_THRESHOLD:
            status = "BLOCK"
        elif confidence >= WARNING_THRESHOLD:
            status = "WARNING"
        else:
            status = "ALLOW"

        print("\nSTATUS:")
        print(status)
        print("============================\n")

        # =========================================
        # RESPONSE
        # =========================================
        return jsonify({
            "status": status,
            "prediction": prediction,
            "confidence": round(confidence, 2)
        })

    except Exception as e:
        print("ERROR :", str(e))
        return jsonify({
            "status": "ERROR",
            "message": str(e)
        })

# =========================================================
# RUN SERVER
# =========================================================
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
