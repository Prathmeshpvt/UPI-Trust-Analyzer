PAYMENT_KEYWORDS = [
    "pay now",
    "scan qr",
    "scan & pay",
    "upi",
    "payment",
    "complete payment",
    "verify kyc",
    "kyc",
    "bank account",
    "refund",
    "cashback",
    "claim reward",
    "wallet",
    "security deposit",
    "pay ₹",
    "pay rs",
    "send money",
    "receive money",
    "otp",
    "verify account",
    "aadhaar",
    "pan card"
]


OFFICIAL_PAYMENT_BRANDS = [
    "phonepe",
    "google pay",
    "gpay",
    "paytm",
    "bhim",
    "amazon pay",
    "paypal",
    "visa",
    "mastercard",
    "rupay"
]

def analyze_payment_page(text):

    if not text:
        return {
            "score": 0,
            "level": "LOW",
            "keywords": []
        }

    text = text.lower()
    
    for brand in OFFICIAL_PAYMENT_BRANDS:
        if brand in text:
           return {
            "score": 0,
            "level": "LOW",
            "keywords": [],
        }

    found = []

    for keyword in PAYMENT_KEYWORDS:

        if keyword in text:
            found.append(keyword)

    score = min(len(found) * 10, 100)

    if score >= 70:
        level = "HIGH"

    elif score >= 40:
        level = "MEDIUM"

    else:
        level = "LOW"

    return {
        "score": score,
        "level": level,
        "keywords": found
    }