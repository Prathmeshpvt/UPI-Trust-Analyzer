from rapidfuzz import fuzz

OFFICIAL_BRANDS = [
    "phonepe",
    "paytm",
    "google pay",
    "gpay",
    "amazon pay",
    "bhim",
    "paypal",
    "visa",
    "mastercard",
    "rupay"
]


def detect_fake_brand(domain):

    if not domain:
        return {
            "official": False,
            "brand": "",
            "similarity": 0,
            "message": "No Domain"
        }

    domain = domain.lower()

    domain = domain.replace("https://", "")
    domain = domain.replace("http://", "")
    domain = domain.replace("www.", "")

    name = domain.split(".")[0]

    # Exact Match
    for brand in OFFICIAL_BRANDS:

        if name == brand:
            return {
                "official": True,
                "brand": brand.title(),
                "similarity": 100,
                "message": "Official Website"
            }

    # Similarity Match
    best_brand = ""
    best_score = 0

    for brand in OFFICIAL_BRANDS:

        score = fuzz.ratio(name, brand)

        if score > best_score:
            best_score = score
            best_brand = brand

    if best_score >= 80:

        return {
            "official": False,
            "brand": best_brand.title(),
            "similarity": best_score,
            "message": "Possible Brand Impersonation"
        }

    return {
        "official": False,
        "brand": "",
        "similarity": best_score,
        "message": "Unknown Website"
    }


# Test
if __name__ == "__main__":

    print(detect_fake_brand("phonepe.com"))
    print(detect_fake_brand("phonepee.com"))
    print(detect_fake_brand("paytm-secure.com"))
    print(detect_fake_brand("gogglepay.com"))