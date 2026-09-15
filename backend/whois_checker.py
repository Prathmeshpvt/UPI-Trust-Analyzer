import whois

def get_whois_info(domain):
    try:
        info = whois.whois(domain)

        creation = info.creation_date
        expiry = info.expiration_date

        if isinstance(creation, list):
            creation = creation[0]

        if isinstance(expiry, list):
            expiry = expiry[0]

        return {
            "registrar": info.registrar if info.registrar else "Unknown",
            "country": info.country if info.country else "Unknown",
            "creation_date": str(creation.date()) if creation else "Unknown",
            "expiry_date": str(expiry.date()) if expiry else "Unknown"
        }

    except Exception:
        return {
            "registrar": "Unknown",
            "country": "Unknown",
            "creation_date": "Unknown",
            "expiry_date": "Unknown"
        }