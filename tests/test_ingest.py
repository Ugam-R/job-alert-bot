from unittest.mock import patch

from app import db, sources
from app.dedupe import make_hash, normalize


def test_normalize_ignores_case_and_punctuation():
    assert normalize("  Senior Python-Dev!! ") == "senior python dev"


def test_make_hash_matches_messy_versions():
    assert make_hash("Python Dev", "Acme") == make_hash(" python  dev ", "ACME")


def test_remoteok_skips_legal_notice():
    fake = [
        {"legal": "terms of service"},
        {"id": 1, "position": "Backend Engineer", "company": "Acme", "tags": ["python"], "url": "https://x/1", "date": "2026-12-18"},
    ]
    with patch.object(sources, "_get_json", return_value=fake):
        jobs = sources.fetch_remoteok()
    assert len(jobs) == 1
    assert jobs[0]["title"] == "Backend Engineer"
    assert jobs[0]["tags"] == "python"


def test_remotive_maps_fields():
    fake = {"jobs": [{"id": 7, "title": "Python Intern", "company_name": "Globex", "candidate_required_location": "Remote", "url": "https://x/7", "tags": ["django"], "publication_date": "2026-12-18T00:00:00"}]}
    with patch.object(sources, "_get_json", return_value=fake):
        jobs = sources.fetch_remotive()
    assert jobs == [{"source": "remotive", "external_id": "7", "title": "Python Intern", "company": "Globex", "location": "Remote", "url": "https://x/7", "tags": "django", "posted_at": "2026-12-18T00:00:00"}]


def test_save_jobs_is_idempotent():
    conn = db.connect(":memory:")
    db.init_db(conn)
    job = {"source": "remoteok", "external_id": "1", "title": "Python Dev", "company": "Acme", "location": "", "url": "", "tags": "", "posted_at": ""}
    assert db.save_jobs(conn, [job]) == 1
    assert db.save_jobs(conn, [job]) == 0
    # same job again from a different source is still a duplicate
    assert db.save_jobs(conn, [{**job, "source": "remotive", "external_id": "99"}]) == 0
    assert conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0] == 1
