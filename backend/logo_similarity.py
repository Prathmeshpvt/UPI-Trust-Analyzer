from brand_detector import detect_brand


def detect_fake_logo(ocr_text):
    text = ocr_text.lower()

    brand = detect_brand(text)

    if brand == "Amazon":
        return {
            "logo": "Amazon",
            "similarity": 100,
            "official": True,
            "message": "Official Amazon Logo"
        }

    elif brand == "Google":
        return {
            "logo": "Google",
            "similarity": 100,
            "official": True,
            "message": "Official Google Logo"
        }

    elif brand == "YouTube":
        return {
            "logo": "YouTube",
            "similarity": 100,
            "official": True,
            "message": "Official YouTube Logo"
        }

    elif brand == "Flipkart":
        return {
            "logo": "Flipkart",
            "similarity": 100,
            "official": True,
            "message": "Official Flipkart Logo"
        }

    return {
        "logo": "Unknown",
        "similarity": 0,
        "official": False,
        "message": "No official logo detected"
    }