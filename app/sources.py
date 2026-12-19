import json
import urllib.parse
import urllib.request

from app import config

TIMEOUT = 20
HEADERS = {"User-Agent": "job-alert-bot (personal project)"}


def _get_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.load(resp)


def fetch_remoteok():
    data = _get_json("https://remoteok.com/api")
    jobs = []
    for item in data:
        # the first entry is a legal notice, not a job
        if not isinstance(item, dict) or not item.get("position"):
            continue
        jobs.append(
            {
                "source": "remoteok",
                "external_id": str(item.get("id", "")),
                "title": item["position"].strip(),
                "company": (item.get("company") or "").strip(),
                "location": (item.get("location") or "").strip(),
                "url": item.get("url") or item.get("apply_url") or "",
                "tags": ", ".join(item.get("tags") or []),
                "posted_at": item.get("date") or "",
            }
        )
    return jobs


def fetch_remotive():
    data = _get_json("https://remotive.com/api/remote-jobs")
    jobs = []
    for item in data.get("jobs", []):
        if not item.get("title"):
            continue
        jobs.append(
            {
                "source": "remotive",
                "external_id": str(item.get("id", "")),
                "title": item["title"].strip(),
                "company": (item.get("company_name") or "").strip(),
                "location": (item.get("candidate_required_location") or "").strip(),
                "url": item.get("url") or "",
                "tags": ", ".join(item.get("tags") or []),
                "posted_at": item.get("publication_date") or "",
            }
        )
    return jobs


def fetch_adzuna():
    # Adzuna aggregates Indian job boards; one page of 50 newest "intern" jobs per run keeps the free quota safe
    if not (config.ADZUNA_APP_ID and config.ADZUNA_APP_KEY):
        raise RuntimeError("set ADZUNA_APP_ID and ADZUNA_APP_KEY in .env (free key from developer.adzuna.com)")
    params = urllib.parse.urlencode(
        {
            "app_id": config.ADZUNA_APP_ID,
            "app_key": config.ADZUNA_APP_KEY,
            "what": "intern",
            "where": "india",
            "results_per_page": 50,
            "sort_by": "date",
            "content-type": "application/json",
        }
    )
    data = _get_json(f"https://api.adzuna.com/v1/api/jobs/in/search/1?{params}")
    jobs = []
    for item in data.get("results", []):
        if not item.get("title"):
            continue
        jobs.append(
            {
                "source": "adzuna",
                "external_id": str(item.get("id", "")),
                "title": item["title"].strip(),
                "company": (item.get("company") or {}).get("display_name", "").strip(),
                "location": (item.get("location") or {}).get("display_name", "").strip(),
                "url": item.get("redirect_url") or "",
                "tags": (item.get("category") or {}).get("label", ""),
                "posted_at": item.get("created") or "",
            }
        )
    return jobs


SOURCES = [fetch_adzuna, fetch_remoteok, fetch_remotive]
