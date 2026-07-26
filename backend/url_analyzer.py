import requests
import validators


def check_https(url):

    if not url.startswith("http"):
        url = "https://" + url

    if not validators.url(url):
        return {
            "valid": False,
            "https": False
        }

    try:

        response = requests.get(url, timeout=5)

        return {

            "valid": True,

            "https": url.startswith("https"),

            "status_code": response.status_code

        }

    except:

        return {

            "valid": False,

            "https": False

        }