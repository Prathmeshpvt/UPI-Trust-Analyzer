import requests
from config import VIRUSTOTAL_API_KEY

def check_virustotal(url):

    api = "https://www.virustotal.com/api/v3/urls"

    headers = {
        "x-apikey": VIRUSTOTAL_API_KEY
    }

    try:
        # URL submit
        response = requests.post(
            api,
            headers=headers,
            data={"url": url}
        )

        if response.status_code != 200:
         return {
        "malicious": False,
        "malicious_count": 0,
        "harmless": 0,
        "message": "VirusTotal Error"
    }

        analysis_id = response.json()["data"]["id"]

        # Analysis result
        report = requests.get(
            f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
            headers=headers
        )

        stats = report.json()["data"]["attributes"]["stats"]

        return {
            "malicious": stats["malicious"] > 0,
            "malicious_count": stats["malicious"],
            "harmless": stats["harmless"]
        }

    except Exception:
        return {
        "malicious": False,
        "malicious_count": 0,
        "harmless": 0,
        "message": "VirusTotal Exception"
    }