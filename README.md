# Job Alert Bot

Pulls job listings from public job boards, removes duplicates, and stores them in a local database. Built with FastAPI.

## Run

```
python -m app.ingest              # fetch jobs and save new ones
python -m app.digest              # send matching new jobs to Telegram
uvicorn app.main:app --reload     # then open http://127.0.0.1:8000/jobs
pytest                            # run tests
```

## Run automatically (GitHub Actions)

`.github/workflows/daily.yml` runs `ingest` + `digest` every day at 9:00 AM IST on GitHub's servers and commits `jobs.db` back so already-sent jobs aren't sent again.

One-time setup on the repo (private):

1. Settings → Secrets and variables → Actions → add `TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID`, `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`
2. Settings → Actions → General → Workflow permissions → **Read and write** → Save
3. Actions tab → "daily digest" → **Run workflow** to test now

## Files

- `app/sources.py` — fetches and normalizes listings: Adzuna India (internships), RemoteOK, Remotive
- `app/dedupe.py` — turns company + title into a fingerprint so the same job is never saved twice
- `app/db.py` — SQLite storage (`jobs.db`)
- `app/ingest.py` — runs every source and prints how many new jobs were found
- `app/main.py` — web API, `GET /jobs` returns the newest saved jobs
- `app/config.py` — settings: keywords to match, Telegram + Adzuna keys (read from `.env`)
- `app/digest.py` — filters new jobs (intern role + skill keyword + not US/UK) and sends them as Telegram messages

## `.env`

```
TELEGRAM_TOKEN=...      # from @BotFather
TELEGRAM_CHAT_ID=...    # your Telegram numeric id
ADZUNA_APP_ID=...       # free signup at developer.adzuna.com
ADZUNA_APP_KEY=...
```
