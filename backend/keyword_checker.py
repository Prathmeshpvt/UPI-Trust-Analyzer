keywords = [
    "free",
    "gift",
    "offer",
    "reward",
    "cashback",
    "win",
    "lottery",
    "upi",
    "payment",
    "verify"
]


def check_keywords(url):

    url = url.lower()

    for word in keywords:

        if word in url:

            return True

    return False