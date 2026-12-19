import sqlite3

from app.config import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY,
    dedupe_hash TEXT NOT NULL UNIQUE,
    source TEXT NOT NULL,
    external_id TEXT NOT NULL,
    title TEXT NOT NULL,
    company TEXT NOT NULL,
    location TEXT,
    url TEXT,
    tags TEXT,
    posted_at TEXT,
    first_seen_at TEXT NOT NULL DEFAULT (datetime('now')),
    sent_at TEXT
)
"""


def connect(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn):
    conn.execute(SCHEMA)
    # jobs.db created before sent_at existed still needs the column
    if "sent_at" not in [r[1] for r in conn.execute("PRAGMA table_info(jobs)")]:
        conn.execute("ALTER TABLE jobs ADD COLUMN sent_at TEXT")
    conn.commit()


def save_jobs(conn, jobs):
    from app.dedupe import make_hash

    before = conn.total_changes
    conn.executemany(
        """INSERT OR IGNORE INTO jobs
           (dedupe_hash, source, external_id, title, company, location, url, tags, posted_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        [
            (
                make_hash(j["title"], j["company"]),
                j["source"],
                j["external_id"],
                j["title"],
                j["company"],
                j["location"],
                j["url"],
                j["tags"],
                j["posted_at"],
            )
            for j in jobs
        ],
    )
    conn.commit()
    return conn.total_changes - before
