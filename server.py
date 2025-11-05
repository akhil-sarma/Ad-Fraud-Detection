from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all domains (can restrict later)

@app.route('/detect', methods=['POST'])
def detect_fraud():
    try:
        ads = request.json.get('ads', [])

        # Simple rule-based fraud logic:
        # Count ads that are suspiciously small (e.g., pixel stuffing)
        fraud_score = sum(1 for ad in ads if ad['width'] < 20 or ad['height'] < 20)

        return jsonify({"score": fraud_score})

    except Exception as e:
        return jsonify({"error": "Server error", "details": str(e)}), 500

if __name__ == "__main__":
    # HTTPS mode with self-signed cert
    app.run(host="0.0.0.0", port=5000, ssl_context=("cert.pem", "key.pem"))
