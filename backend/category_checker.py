def get_category(domain):

    domain = domain.lower()

    if "youtube" in domain:
        return "Video Streaming"

    elif "amazon" in domain:
        return "E-Commerce"

    elif "flipkart" in domain:
        return "E-Commerce"

    elif "paytm" in domain:
        return "Payment"

    elif "phonepe" in domain:
        return "Payment"

    elif "google" in domain:
        return "Search Engine"

    elif "github" in domain:
        return "Developer Platform"

    elif "linkedin" in domain:
        return "Professional Network"

    elif "facebook" in domain:
        return "Social Media"

    elif "instagram" in domain:
        return "Social Media"

    elif "x.com" in domain or "twitter" in domain:
        return "Social Media"

    else:
        return "Unknown"