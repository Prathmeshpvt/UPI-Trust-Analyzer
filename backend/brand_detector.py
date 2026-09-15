def detect_brand(url):

    url = url.lower()

    brands = {
        "Google": ["google"],
        "Amazon": ["amazon"],
        "Facebook": ["facebook", "fb"],
        "Instagram": ["instagram"],
        "Microsoft": ["microsoft", "outlook", "live"],
        "Apple": ["apple", "icloud"],
        "Paytm": ["paytm"],
        "PhonePe": ["phonepe"],
        "SBI": ["sbi", "sbionline"],
        "HDFC": ["hdfc"],
        "ICICI": ["icici"],
        "Axis Bank": ["axisbank"]
    }

    for brand, keywords in brands.items():
        for keyword in keywords:
            if keyword in url:
                return brand

    return "Unknown"