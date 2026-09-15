def calculate_scam_probability(
    visual_result,
    payment_result,
    intent_result,
    brand_result,  # brand_ai_result
    vt_result,     # virustotal_result
    google_result, # google_phishing
    html_result
):
    score = 0
    reasons = []

    # 1. Google Safe Browsing
    if google_result:
        score += 50
        reasons.append("Google Safe Browsing Flagged")

    # 2. VirusTotal Check
    if vt_result and vt_result.get("malicious"):
        score += min(40, vt_result.get("malicious_count", 0) * 5)
        reasons.append("VirusTotal Malware Detected")

    # 3. Fake Brand Check
    if brand_result and not brand_result.get("official", True):
        score += 30
        reasons.append("Brand Impersonation Detected")

    # 4. Login Form Check (Only when fake brand)
    if html_result and html_result.get("login_form") and brand_result and not brand_result.get("official", True):
        score += 10
        reasons.append("Suspicious Login Form")

    # 5. Payment Intent Analysis
    if intent_result:
        if intent_result.get("intent") == "HIGH":
            score += 25
            reasons.append("Suspicious Payment Intent")
        elif intent_result.get("intent") == "MEDIUM":
            score += 10

    # 6. Visual Risk (Only for non-official websites)
    if brand_result and not brand_result.get("official", True) and visual_result:
        score += visual_result.get("risk", 0) * 0.10

    # 7. Payment Page Check (Only if fake brand)
    if payment_result and payment_result.get("score", 0) > 0 and brand_result and not brand_result.get("official", True):
        score += payment_result.get("score", 0) * 0.10

    # Total Score Cap (0 - 100)
    score = round(min(score, 100))

    # Determine Risk Level
    if score >= 70:
        level = "HIGH"
    elif score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    # Default reason if no threats found
    if not reasons:
        reasons.append("No major scam indicators found.")

    # Remove duplicates while preserving order
    reasons = list(dict.fromkeys(reasons))

    return {
        "score": score,
        "level": level,
        "reasons": reasons
    }