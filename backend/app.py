import os
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS

from reputation import calculate_reputation
from url_analyzer import check_https
from ssl_checker import check_ssl
from keyword_checker import check_keywords
from risk_calculator import calculate_risk
from google_safe_browsing import check_google_safe_browsing
from virustotal_checker import check_virustotal
from domain_checker import get_domain_age
from upi_checker import check_upi_id
from category_checker import get_category
from url_features import extract_url_features
from html_checker import check_login_form
from screenshot_capture import capture_screenshot
from ocr_reader import extract_text
from visual_ai import analyze_visual_text
from brand_ai import detect_brand_from_text, check_brand_impersonation
from title_checker import get_page_title
from payment_ai import analyze_payment_page
from payment_intent_ai import analyze_payment_intent
from scam_ai import calculate_scam_probability
from brand_similarity import detect_fake_brand
from ai_verdict import generate_ai_verdict
from official_sites import get_official_site


from logo_similarity import detect_fake_logo
from community_db import add_report, get_reports
from reputation_db import save_scan, get_reputation

from brand_detector import detect_brand
from brand_verifier import verify_brand
from whois_checker import get_whois_info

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

    # 1. Basic Domain & Brand Extraction
    domain = url.replace("https://", "").replace("http://", "").split("/")[0]
    brand_similarity = detect_fake_brand(domain)
    brand = detect_brand(url)
    official_site = get_official_site(brand)
    brand_check = verify_brand(brand, domain)

    category = get_category(domain)
    page_title = get_page_title(url)
    print("PAGE TITLE:", page_title)

    # 2. URL, Safe Browsing, & VirusTotal Checks
    url_features = extract_url_features(url)
    google_phishing = check_google_safe_browsing(url)
    print("Google Safe:", google_phishing)
    virustotal_result = check_virustotal(url)

    # 3. Screenshot + OCR + AI Visual Analysis
    html_result = check_login_form(url)
    screenshot = capture_screenshot(url)
    ocr_text = extract_text(screenshot) or ""
    logo_result = detect_fake_logo(ocr_text)

    visual_result = analyze_visual_text(ocr_text)
    payment_result = analyze_payment_page(ocr_text)
    intent_result = analyze_payment_intent(ocr_text)

    ocr_brand = detect_brand_from_text(ocr_text)
    title_brand = detect_brand_from_text(page_title or "")
    brand_ai_result = check_brand_impersonation(ocr_brand, domain)

    print("OCR TEXT:", ocr_text)
    print("OCR BRAND:", ocr_brand)

    # 4. Website Infrastructure Checks
    https_result = check_https(url)
    ssl_result = check_ssl(domain)
    age = get_domain_age(domain)
    whois_info = get_whois_info(domain)
    keyword = check_keywords(url)

    # 5. UPI Verification
    upi_result = check_upi_id(upi)

    # 6. Risk & Scam Calculation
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

    scam_result = calculate_scam_probability(
        visual_result,
        payment_result,
        intent_result,
        brand_ai_result,
        virustotal_result,
        google_phishing,
        html_result
    )
    scam_result["reasons"] = list(set(scam_result.get("reasons", [])))

    # 7. Collect Reasons for User Summary
    reasons = []

    if brand_similarity["similarity"] >= 80 and not brand_similarity["official"]:
        reasons.append("🚨 Possible Brand Clone Detected")

    if not brand_check["official"]:
        reasons.append("⚠ Unofficial Domain")

    if virustotal_result["malicious"]:
        reasons.append(
            f"🚨 VirusTotal: Detected by {virustotal_result['malicious_count']} Security Engines"
        )
    else:
        reasons.append("✅ VirusTotal: No Malware Detected")

    if google_phishing:
        reasons.append("🚨 Google Safe Browsing: Phishing Website Detected")
    else:
        reasons.append("✅ Google Safe Browsing: No Threat Found")

    reasons.append("HTTPS Enabled" if https_result["https"] else "HTTPS Not Enabled")
    reasons.append("SSL Certificate Valid" if ssl_result else "SSL Certificate Invalid")

    if age >= 5:
        reasons.append(f"Domain Age: {age} Years")
    else:
        reasons.append(f"New Domain: {age} Years")

    reasons.append(
        "Suspicious Keywords Found" if keyword else "No Suspicious Keywords"
    )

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

    # Calculate overall risk score
    risk_score = max(0, 100 - scam_result["score"])

    # 8. Reputation & Database Recording
    reputation = calculate_reputation(
        age,
        ssl_result,
        virustotal_result,
        google_phishing,
        brand_check["official"],
        risk_score
    )

    # 9. ML Model Prediction
    ml_features = [[
        int(https_result["https"]),
        age,
        int(ssl_result),
        int(keyword),
        1
    ]]

    prediction = model.predict(ml_features)[0]
    prediction_text = "SAFE WEBSITE" if prediction == 0 else "HIGH RISK WEBSITE"

    save_scan(domain, risk_score, prediction_text)
    history = get_reputation(domain)

    recommendation = (
        "Safe for UPI Payments"
        if prediction == 0
        else "Avoid making UPI Payments"
    )

    # 10. Generate Final AI Verdict
    ai_result = generate_ai_verdict(
        prediction=prediction_text,
        trust_score=risk_score,
        brand_official=brand_check["official"],
        google_safe=not google_phishing,
        vt_malicious=virustotal_result["malicious"],
        login_form=html_result["login_form"],
        payment_intent=intent_result["intent"],
        scam_level=scam_result["level"],
        reasons=reasons
    )

    explanation = []

    if brand_check["official"]:
       explanation.append("✅ Official brand verified")
    else:
       explanation.append("❌ Brand verification failed")

    if https_result["https"]:
      explanation.append("✅ HTTPS connection is secure")
    else:
     explanation.append("❌ Website is not using HTTPS")

    if ssl_result:
      explanation.append("✅ SSL certificate is valid")
    else:
      explanation.append("❌ Invalid SSL certificate")

    if age >= 5:
      explanation.append(f"✅ Old domain ({age} years)")
    else:
      explanation.append(f"⚠ New domain ({age} years)")

    if google_phishing:
      explanation.append("❌ Google Safe Browsing detected a threat")
    else:
      explanation.append("✅ Google Safe Browsing passed")

    if virustotal_result["malicious"]:
       explanation.append(
        f"❌ VirusTotal flagged by {virustotal_result['malicious_count']} engines"
    )
    else:
      explanation.append("✅ VirusTotal found no malware")

    if html_result["login_form"]:
      explanation.append("ℹ Login page detected")

    print("========== AI RESULT ==========")
    print(ai_result)
    print("AI Verdict:", ai_result.get("verdict"))
    print("AI Summary:", ai_result.get("summary"))
    print("AI Confidence:", ai_result.get("confidence"))
    print("AI Reasons:", ai_result.get("reasons"))
    print("================================")
  

    # 11. Return Unified JSON Response
    return jsonify({
        "url": domain,
        "brand": brand,
        "official_brand": brand_check["official"],
        "official_site": official_site,
        "category": category,
        "https": https_result["https"],
        "ssl": ssl_result,
        "domain_age": age,
        "suspicious_keyword": keyword,
        "risk_score": risk_score,
        "prediction": prediction_text,
        "recommendation": recommendation,
        "scan_count": history["total"],
        "average_score": history["average"],
         "last_scan": history["last"],
         "trend": history["trend"],
        "reasons": reasons,
        "virustotal_malicious": virustotal_result["malicious"],
        "google_safe": not google_phishing,
        "virustotal_count": virustotal_result["malicious_count"],
        "upi_valid": upi_result["valid"],
        "upi_suspicious": upi_result["suspicious"],
        "login_form": html_result["login_form"],
        "password_field": html_result["password_field"],
        "ocr_text": ocr_text,
        "page_title": page_title,
        "title_brand": title_brand,
        "ocr_brand": ocr_brand,
        "brand_official": brand_ai_result["official"],
        "brand_message": brand_ai_result["message"],
        "brand_similarity": brand_similarity["similarity"],
        "brand_clone": not brand_similarity["official"],
        "brand_clone_message": brand_similarity["message"],
        "matched_brand": brand_similarity["brand"],
        "visual_risk": visual_result["risk"],
        "visual_level": visual_result["level"],
        "visual_reasons": visual_result["reasons"],
        "payment_score": payment_result["score"],
        "payment_level": payment_result["level"],
        "payment_keywords": payment_result["keywords"],
        "payment_intent": intent_result["intent"],
        "payment_intent_score": intent_result["score"],
        "payment_intent_reason": intent_result["reason"],
        "overall_scam_score": scam_result["score"],
        "overall_scam_level": scam_result["level"],
        "overall_scam_reasons": scam_result["reasons"],
      
       "reputation_score": history["average"],

       "reputation_level":
       "🟢 Trusted Website" if history["average"] >= 80
      else "🟡 Medium Reputation" if history["average"] >= 50
      else "🔴 Poor Reputation",
        "logo_name": logo_result["logo"],
        "logo_similarity": logo_result["similarity"],
        "logo_official": logo_result["official"],
        "logo_message": logo_result["message"],

        "ai_verdict": ai_result.get("verdict", ""),
        "ai_confidence": ai_result.get("confidence", 0),
        "ai_summary": ai_result.get("summary", ""),
        "ai_reasons": ai_result.get("reasons", []),
        "ai_explanation": explanation,

        "registrar": whois_info["registrar"],
        "country": whois_info["country"],
        "creation_date": whois_info["creation_date"],
        "expiry_date": whois_info["expiry_date"],
        
    })



@app.route("/report", methods=["POST"])
def report():

    data = request.get_json()

    domain = data["domain"]
    report = data["report"]

    add_report(domain, report)

    return jsonify({
        "success": True
    })


@app.route("/community/<domain>")
def community(domain):

    return jsonify(get_reports(domain))

if __name__ == "__main__":
    app.run(debug=True)