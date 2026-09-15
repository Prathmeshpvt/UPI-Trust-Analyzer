import sqlite3

DB = "community.db"


def init_db():

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS reports(

        domain TEXT,
        report TEXT

    )
    """)

    conn.commit()
    conn.close()


def add_report(domain, report):

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    c.execute(

        "INSERT INTO reports(domain,report) VALUES(?,?)",

        (domain, report)

    )

    conn.commit()

    conn.close()


def get_reports(domain):

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    c.execute(

        "SELECT COUNT(*) FROM reports WHERE domain=? AND report='safe'",

        (domain,)

    )

    safe = c.fetchone()[0]

    c.execute(

        "SELECT COUNT(*) FROM reports WHERE domain=? AND report='scam'",

        (domain,)

    )

    scam = c.fetchone()[0]

    conn.close()

    total = safe + scam

    ratio = 100 if total == 0 else round((safe / total) * 100)

    return {

        "safe": safe,

        "scam": scam,

        "ratio": ratio

    }


init_db()