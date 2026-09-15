def generate_ai_verdict(
    scam_result,
    brand_result,
    vt_result,
    google_result,
    ssl_result,
    https_result
):

    reasons = []

    if brand_result["official"]:
        reasons.append("Official Brand")
    else:
        reasons.append("Fake Brand")

    if https_result["https"]:
        reasons.append("HTTPS Enabled")

    if ssl_result:
        reasons.append("SSL Valid")

    if not google_result:
        reasons.append("No Google Safe Browsing Threat")
    else:
        reasons.append("Google Safe Browsing Flagged")

    if not vt_result["malicious"]:
        reasons.append("No Malware Detected")
    else:
        reasons.append("VirusTotal Malware Found")

    if scam_result["score"] < 40:

        verdict = (
            "This website appears genuine because it passed most security checks."
        )

    elif scam_result["score"] < 70:

        verdict = (
            "This website has some suspicious indicators. Proceed carefully."
        )

    else:

        verdict = (
            "This website appears highly suspicious and may be a phishing or scam website."
        )

    return {

        "verdict": verdict,

        "confidence": 100 - scam_result["score"],

        "reasons": reasons

    }