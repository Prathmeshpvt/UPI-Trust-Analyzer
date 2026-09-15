def calculate_score_breakdown(
    https,
    ssl,
    brand,
    vt_clean,
    google_safe
):

    breakdown = []

    score = 0

    if https:
        breakdown.append({"name": "HTTPS", "score": 20})
        score += 20
    else:
        breakdown.append({"name": "HTTPS", "score": 0})

    if ssl:
        breakdown.append({"name": "SSL Certificate", "score": 20})
        score += 20
    else:
        breakdown.append({"name": "SSL Certificate", "score": 0})

    if brand:
        breakdown.append({"name": "Official Brand", "score": 20})
        score += 20
    else:
        breakdown.append({"name": "Official Brand", "score": 0})

    if vt_clean:
        breakdown.append({"name": "VirusTotal", "score": 20})
        score += 20
    else:
        breakdown.append({"name": "VirusTotal", "score": 0})

    if google_safe:
        breakdown.append({"name": "Google Safe Browsing", "score": 20})
        score += 20
    else:
        breakdown.append({"name": "Google Safe Browsing", "score": 0})

    return {
        "total": score,
        "items": breakdown
    }