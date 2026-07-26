import re

def check_upi_id(upi):

    pattern = r'^[6-9]\d{9}@[a-zA-Z0-9]+$'

    valid = bool(re.match(pattern, upi))

    suspicious = False

    keywords = [
        "gift",
        "reward",
        "offer",
        "free",
        "cash",
        "win",
        "loan"
    ]

    for word in keywords:
        if word in upi.lower():
            suspicious = True
            break

    return {
        "valid": valid,
        "suspicious": suspicious
    }