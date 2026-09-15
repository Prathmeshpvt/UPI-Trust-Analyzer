def analyze_visual_text(text):

    text = text.lower()

    risk = 0
    reasons = []

    # High-risk phishing keywords
    high_keywords = {
        "password": 25,
        "otp": 25,
        "verify account": 25,
        "update kyc": 30,
        "confirm password": 25,
        "login now": 20,
        "suspended": 25,
        "click here": 20,
        "claim reward": 20,
        "limited time": 15,
        "win prize": 20
    }

    # Normal payment words (official websites also use these)
    normal_keywords = {
        "payment": 3,
        "upi": 3,
        "bank": 3,
        "account": 3,
        "credit card": 3,
        "debit card": 3
    }

    for word, score in high_keywords.items():
        if word in text:
            risk += score
            reasons.append(f"{word.title()} Detected")

    for word, score in normal_keywords.items():
        if word in text:
            risk += score
            reasons.append(f"{word.title()} Mentioned")

    risk = min(risk, 100)

    if risk >= 60:
        level = "HIGH"
    elif risk >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "risk": risk,
        "level": level,
        "reasons": reasons
    }