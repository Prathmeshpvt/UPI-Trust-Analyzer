import sqlite3

DB = "history.db"


def init_db():

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS history(

        domain TEXT,
        score INTEGER,
        prediction TEXT,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_scan(domain, score, prediction):

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    c.execute(
        "INSERT INTO history(domain,score,prediction) VALUES(?,?,?)",
        (domain, score, prediction)
    )

    conn.commit()
    conn.close()


def get_reputation(domain):

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    c.execute(
        "SELECT COUNT(*),AVG(score),MAX(date) FROM history WHERE domain=?",
        (domain,)
    )

    row = c.fetchone()

    conn.close()

    total = row[0] or 0
    avg = round(row[1] or 0)
    last = row[2] or "Never"

    if avg >= 80:
        trend = "🟢 Stable"

    elif avg >= 50:
        trend = "🟡 Medium"

    else:
        trend = "🔴 Dangerous"

    return {

        "total": total,
        "average": avg,
        "last": last,
        "trend": trend

    }


init_db()