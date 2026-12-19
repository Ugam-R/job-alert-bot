from app import db, sources


def ingest(conn):
    total_new = 0
    for fetch in sources.SOURCES:
        name = fetch.__name__.removeprefix("fetch_")
        try:
            jobs = fetch()
        except Exception as e:  # one dead source shouldn't kill the run
            print(f"{name}: failed ({e})")
            continue
        new = db.save_jobs(conn, jobs)
        total_new += new
        print(f"{name}: fetched {len(jobs)}, new {new}")
    return total_new


if __name__ == "__main__":
    conn = db.connect()
    db.init_db(conn)
    ingest(conn)
    conn.close()
