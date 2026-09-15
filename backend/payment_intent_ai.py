HIGH_RISK_PATTERNS = [
    "verify kyc",
    "pay ₹1",
    "pay rs 1",
    "claim cashback",
    "claim reward",
    "security deposit",
    "verify account",
    "unlock account",
    "bank verification",
    "update pan",
    "update aadhaar",
    "scan qr to receive money",
    "enter otp",
    "enter password",
    "confirm payment"
]

LOW_RISK_BRANDS = [
    "phonepe",
    "paytm",
    "google pay",
    "gpay",
    "amazon pay",
    "bharatpe",
    "bhim",
    "upi lite"
]


def analyze_payment_intent(text):

    if not text:
        return {
            "intent": "LOW",
            "score": 0,
            "reason": "No payment text found"
        }

    text = text.lower()

    # Official payment brands
    for brand in LOW_RISK_BRANDS:
        if brand in text:
            return {
                "intent": "LOW",
                "score": 10,
                "reason": "Official Payment Website"
            }

    # Dangerous phishing patterns
    for pattern in HIGH_RISK_PATTERNS:
        if pattern in text:
            return {
                "intent": "HIGH",
                "score": 95,
                "reason": pattern
            }

    return {
        "intent": "LOW",
        "score": 15,
        "reason": "General Payment Information"
    }