import os
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS

from url_analyzer import check_https
from ssl_checker import check_ssl
from keyword_checker import check_keywords
from risk_calculator import calculate_risk
from domain_checker import get_domain_age
from upi_checker import check_upi_id
from category_checker import get_category
from url_features import extract_url_features

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "ml_model", "upi_model.pkl")
model = joblib.load(model_path)


@app.route("/")
def home():
    return "UPI Trust Analyzer Backend Running Successfully!"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    url = data["url"].strip()
    upi = data.get("upi", "").strip()

    domain = url.replace("https://", "").replace("http://", "").split("/")[0]

    category = get_category(domain)

    url_features = extract_url_features(url)

    # Website Checks
    https_result = check_https(url)
    ssl_result = check_ssl(domain)
    age = get_domain_age(domain)
    keyword = check_keywords(url)

    # UPI Check
    upi_result = check_upi_id(upi)

    # Risk Score
    features = {
    "https": https_result["https"],
    "ssl": ssl_result,
    "domain_age": age,
    "suspicious": keyword,

    "url_length": url_features["url_length"],
    "has_ip": url_features["has_ip"],
    "has_at": url_features["has_at"],
    "has_hyphen": url_features["has_hyphen"],
    "dot_count": url_features["dot_count"],
    "digit_count": url_features["digit_count"],
    "suspicious_tld": url_features["suspicious_tld"]
}

    risk_score = calculate_risk(features)

    # ML Prediction
    ml_features = [[
        int(https_result["https"]),
        age,
        int(ssl_result),
        int(keyword),
        1
    ]]

    prediction = model.predict(ml_features)[0]

    # Reasons
    reasons = []

    if https_result["https"]:
        reasons.append("HTTPS Enabled")
    else:
        reasons.append("HTTPS Not Enabled")

    if ssl_result:
        reasons.append("SSL Certificate Valid")
    else:
        reasons.append("SSL Certificate Invalid")

    if age >= 5:
        reasons.append(f"Domain Age: {age} Years")
    else:
        reasons.append(f"New Domain: {age} Years")

    if keyword:
        reasons.append("Suspicious Keywords Found")
    else:
        reasons.append("No Suspicious Keywords")

    # Extra URL Feature Analysis

    if url_features["has_ip"]:
        reasons.append("⚠ IP Address Used in URL")

    if url_features["has_at"]:
        reasons.append("⚠ '@' Symbol Found")

    if url_features["has_hyphen"]:
        reasons.append("⚠ Hyphen Used in Domain")

    if url_features["suspicious_tld"]:
        reasons.append("⚠ Suspicious Domain Extension")

    if url_features["url_length"] > 75:
        reasons.append("⚠ Long URL Detected")

    # Recommendation
    if prediction == 0:
        recommendation = "Safe for UPI Payments"
    else:
        recommendation = "Avoid making UPI Payments"

    return jsonify({

        "url": domain,

        "category": category,

        "https": https_result["https"],

        "ssl": ssl_result,

        "domain_age": age,

        "suspicious_keyword": keyword,

        "risk_score": risk_score,

        "prediction":
            "SAFE WEBSITE"
            if prediction == 0
            else "HIGH RISK WEBSITE",

        "reasons": reasons,

        "recommendation": recommendation,

        "upi_valid": upi_result["valid"],

        "upi_suspicious": upi_result["suspicious"]

    })


if __name__ == "__main__":
    app.run(debug=True)