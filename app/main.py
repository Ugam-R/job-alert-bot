from fastapi import FastAPI

from app import db

app = FastAPI(title="Job Alert Bot")


@app.get("/jobs")
def list_jobs(limit: int = 50):
    conn = db.connect()
    db.init_db(conn)
    rows = conn.execute(
        "SELECT * FROM jobs ORDER BY first_seen_at DESC, id DESC LIMIT ?", (limit,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
