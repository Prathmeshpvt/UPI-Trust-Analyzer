OFFICIAL_SITES = {

    "phonepe": "https://www.phonepe.com",

    "paytm": "https://paytm.com",

    "google pay": "https://pay.google.com",

    "gpay": "https://pay.google.com",

    "bhim": "https://www.bhimupi.org.in",

    "amazon pay": "https://pay.amazon.in",

    "paypal": "https://www.paypal.com",

    "visa": "https://visa.com",

    "mastercard": "https://mastercard.com",

    "rupay": "https://rupay.co.in"

}


def get_official_site(brand):

    if not brand:
        return ""

    return OFFICIAL_SITES.get(brand.lower(), "")