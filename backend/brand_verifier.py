def verify_brand(brand, domain):

    official_domains = {
        "Google": ["google.com"],
        "Amazon": ["amazon.com", "amazon.in"],
        "Facebook": ["facebook.com"],
        "Instagram": ["instagram.com"],
        "Microsoft": ["microsoft.com", "live.com", "outlook.com"],
        "Apple": ["apple.com", "icloud.com"],
        "Paytm": ["paytm.com"],
        "PhonePe": ["phonepe.com"],
        "SBI": ["sbi.co.in", "sbionline.com"],
        "HDFC": ["hdfcbank.com"],
        "ICICI": ["icicibank.com"],
        "Axis Bank": ["axisbank.com"]
    }

    if brand == "Unknown":
        return {
            "official": True,
            "message": "Unknown Brand"
        }

    allowed = official_domains.get(brand, [])

    for official in allowed:
        if official in domain:
            return {
                "official": True,
                "message": "Official Website"
            }

    return {
        "official": False,
        "message": f"Possible Fake {brand} Website"
    }