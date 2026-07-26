import re
from urllib.parse import urlparse

def extract_url_features(url):

    parsed = urlparse(url)
    domain = parsed.netloc

    features = {}

    # 1. URL Length
    features["url_length"] = len(url)

    # 2. IP Address in URL
    ip_pattern = r"(\d{1,3}\.){3}\d{1,3}"
    features["has_ip"] = bool(re.search(ip_pattern, domain))

    # 3. @ Symbol
    features["has_at"] = "@" in url

    # 4. Hyphen in Domain
    features["has_hyphen"] = "-" in domain

    # 5. Number of Dots
    features["dot_count"] = domain.count(".")

    # 6. Number of Digits
    features["digit_count"] = sum(c.isdigit() for c in domain)

    # 7. Suspicious TLD
    suspicious_tlds = [
        ".xyz",
        ".top",
        ".click",
        ".loan",
        ".gq",
        ".tk",
        ".cf"
    ]

    features["suspicious_tld"] = any(domain.endswith(tld) for tld in suspicious_tlds)

    return features