from unittest.mock import patch

from app import db, digest, sources


def _job(title, tags="", location=""):
    return {"source": "adzuna", "external_id": title, "title": title, "company": "Acme", "location": location, "url": "https://x", "tags": tags, "posted_at": ""}


def test_matches_requires_intern_role():
    assert digest.matches(_job("Python Intern"))
    assert digest.matches(_job("Software Engineer Intern"))
    assert not digest.matches(_job("Senior Python Developer"))


def test_matches_requires_skill_keyword():
    assert not digest.matches(_job("Marketing Intern"))


def test_matches_drops_other_countries():
    assert not digest.matches(_job("Python Intern", location="New York, NY"))
    assert not digest.matches(_job("Python Intern", location="London, UK"))
    assert digest.matches(_job("Python Intern", location="Bengaluru, Karnataka"))
    assert digest.matches(_job("Python Intern", location="Remote"))


def test_adzuna_maps_fields():
    fake = {"results": [{"id": 5, "title": "Python Intern", "company": {"display_name": "Globex"}, "location": {"display_name": "Pune, Maharashtra"}, "redirect_url": "https://x/5", "category": {"label": "IT Jobs"}, "created": "2026-12-18T00:00:00Z"}]}
    with patch.object(sources, "_get_json", return_value=fake), patch.object(sources.config, "ADZUNA_APP_ID", "a"), patch.object(sources.config, "ADZUNA_APP_KEY", "k"):
        jobs = sources.fetch_adzuna()
    assert jobs == [{"source": "adzuna", "external_id": "5", "title": "Python Intern", "company": "Globex", "location": "Pune, Maharashtra", "url": "https://x/5", "tags": "IT Jobs", "posted_at": "2026-12-18T00:00:00Z"}]


def test_run_sends_and_marks_only_matches():
    conn = db.connect(":memory:")
    db.init_db(conn)
    db.save_jobs(conn, [_job("Python Intern"), _job("Accountant"), _job("Python Intern", location="London, UK")])
    sent = []
    with patch.object(digest, "send", side_effect=lambda text: sent.append(text) or True):
        assert digest.run(conn) == 1
        assert digest.run(conn) == 0
    assert len(sent) == 1 and "Python Intern" in sent[0] and "London" not in sent[0]
