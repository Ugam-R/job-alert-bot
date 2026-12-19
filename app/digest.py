import json
import re
import urllib.parse
import urllib.request

from app import config, db

BATCH = 10  # Telegram rejects messages over 4096 characters


def _has_word(text, words):
    return any(re.search(rf"\b{re.escape(w)}\b", text, re.I) for w in words)


def matches(job):
    if not _has_word(job["title"], config.ROLE_WORDS):
        return False
    if not _has_word(f"{job['title']} {job['tags']}", config.KEYWORDS):
        return False
    location = job["location"] or ""
    if re.search(config.US_STATE_PATTERN, location):
        return False
    return not any(bad in location.lower() for bad in config.BLOCKED_LOCATIONS)


def format_batch(jobs):
    return "\n\n".join(
        f"{j['title']} — {j['company']}" + (f" ({j['location']})" if j["location"] else "") + f"\n{j['url']}"
        for j in jobs
    )


def send(text):
    url = f"https://api.telegram.org/bot{config.TELEGRAM_TOKEN}/sendMessage"
    data = urllib.parse.urlencode(
        {"chat_id": config.TELEGRAM_CHAT_ID, "text": text, "disable_web_page_preview": "true"}
    ).encode()
    with urllib.request.urlopen(url, data=data, timeout=20) as resp:
        return json.load(resp)["ok"]


def run(conn):
    rows = conn.execute("SELECT * FROM jobs WHERE sent_at IS NULL ORDER BY posted_at DESC, id DESC").fetchall()
    jobs = [r for r in rows if matches(r)]
    if not jobs:
        print("nothing new matches your keywords")
        return 0
    for i in range(0, len(jobs), BATCH):
        batch = jobs[i : i + BATCH]
        if not send(format_batch(batch)):
            raise RuntimeError("telegram rejected the message")
        conn.executemany("UPDATE jobs SET sent_at = datetime('now') WHERE id = ?", [(j["id"],) for j in batch])
        conn.commit()
    print(f"sent {len(jobs)} jobs")
    return len(jobs)


if __name__ == "__main__":
    if not (config.TELEGRAM_TOKEN and config.TELEGRAM_CHAT_ID):
        raise SystemExit("fill TELEGRAM_TOKEN and TELEGRAM_CHAT_ID in .env first")
    conn = db.connect()
    db.init_db(conn)
    run(conn)
    conn.close()
