OFFICIAL_DOMAINS = {
    "Google": "google.com",
    "YouTube": "youtube.com",
    "Amazon": "amazon.in",
    "Paytm": "paytm.com",
    "Phonepe": "phonepe.com",
    "Facebook": "facebook.com",
    "Instagram": "instagram.com",
    "WhatsApp": "whatsapp.com",
    "Microsoft": "microsoft.com",
    "SBI": "sbi.co.in",
    "HDFC": "hdfcbank.com",
    "ICICI": "icicibank.com",
    "Axis": "axisbank.com"
}


def detect_brand_from_text(text):

    if not text:
        return None

    text = text.lower().strip()

    print("TEXT RECEIVED:", text)

    for brand in OFFICIAL_DOMAINS :

        print("Checking:", brand)

        if brand.lower() in text:

            print("MATCH FOUND:", brand)

            return brand.title()

    return None


def check_brand_impersonation(brand, domain):

    if brand is None:
        return {
            "official": True,
            "message": "No Brand Detected"
        }

    official = OFFICIAL_DOMAINS.get(brand)

    if official is None:
        return {
            "official": True,
            "message": "Unknown Brand"
        }

    domain = domain.lower()

    if official in domain:
        return {
            "official": True,
            "message": "Official Website"
        }

    return {
        "official": False,
        "message": f"Possible Fake {brand} Website"
    }