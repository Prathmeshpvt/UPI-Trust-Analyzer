import whois
from datetime import datetime

def get_domain_age(domain):

    try:
        w = whois.whois(domain)

        creation = w.creation_date

        if isinstance(creation, list):
            creation = creation[0]

        if creation is None:
            return 0

        today = datetime.now()

        age = today.year - creation.year

        return age

    except:
        return 0