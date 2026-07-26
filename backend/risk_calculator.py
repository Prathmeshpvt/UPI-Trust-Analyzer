def calculate_risk(features):

    score = 100

    # HTTPS
    if not features["https"]:
        score -= 30

    # SSL
    if not features["ssl"]:
        score -= 30

    # Domain Age
    if features["domain_age"] < 1:
        score -= 25
    elif features["domain_age"] < 3:
        score -= 15

    # Suspicious Keyword
    if features["suspicious"]:
        score -= 20

    # -------- NEW URL FEATURES --------

    # Long URL
    if features.get("url_length", 0) > 75:
        score -= 10

    # IP Address in URL
    if features.get("has_ip", False):
        score -= 20

    # @ Symbol
    if features.get("has_at", False):
        score -= 15

    # Hyphen
    if features.get("has_hyphen", False):
        score -= 5

    # Too Many Dots
    if features.get("dot_count", 0) > 3:
        score -= 10

    # Suspicious TLD
    if features.get("suspicious_tld", False):
        score -= 15

    if score < 0:
        score = 0

    return score