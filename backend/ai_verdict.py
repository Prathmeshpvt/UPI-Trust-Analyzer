def generate_ai_verdict(
    prediction,
    trust_score,
    brand_official,
    google_safe,
    vt_malicious,
    login_form,
    payment_intent,
    scam_level,
    reasons
):

    confidence = trust_score

    if prediction == "SAFE WEBSITE":
        verdict = "✅ SAFE WEBSITE"

    elif scam_level == "MEDIUM":
        verdict = "⚠ SUSPICIOUS WEBSITE"

    else:
        verdict = "🚨 HIGH RISK WEBSITE"

    ai_reasons = []

    if brand_official:
        ai_reasons.append("Official Brand Verified")

    if google_safe:
        ai_reasons.append("Google Safe Browsing Passed")

    if not vt_malicious:
        ai_reasons.append("VirusTotal Clean")

    if not login_form:
        ai_reasons.append("No Suspicious Login Form")

    if payment_intent == "LOW":
        ai_reasons.append("No Suspicious Payment Intent")

    if len(ai_reasons) == 0:
        ai_reasons = reasons

    return {
    "verdict": verdict,
    "confidence": confidence,
    "summary": (
        "Website appears genuine and safe."
        if verdict == "✅ SAFE WEBSITE"
        else "Multiple security indicators suggest caution."
    ),
    "reasons": ai_reasons
}