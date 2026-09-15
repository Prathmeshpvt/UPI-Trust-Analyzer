def calculate_reputation(age, ssl, vt, google, brand, trust_score):

    reputation = 100

    if age < 1:
        reputation -= 30

    elif age < 3:
        reputation -= 15

    if not ssl:
        reputation -= 20

    if vt["malicious"]:
        reputation -= 40

    if google:
        reputation -= 50

    if not brand:
        reputation -= 20

    reputation = max(0, min(100, reputation))

    if reputation >= 80:
        level = "🟢 Trusted"

    elif reputation >= 50:
        level = "🟡 Medium"

    else:
        level = "🔴 Poor"

    return {
        "score": reputation,
        "level": level
    }