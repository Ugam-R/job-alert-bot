import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "jobs.db"

# read KEY=VALUE lines from .env so secrets never live in the code
_env = ROOT / ".env"
if _env.exists():
    for line in _env.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
ADZUNA_APP_ID = os.environ.get("ADZUNA_APP_ID", "")
ADZUNA_APP_KEY = os.environ.get("ADZUNA_APP_KEY", "")

# a job is sent only if its title has a role word AND title/tags have a skill word
ROLE_WORDS = ["intern", "internship", "fresher", "trainee", "junior", "graduate"]
KEYWORDS = [
    "python", "backend", "back end", "fastapi", "django", "flask",
    "software", "developer", "engineer", "web", "full stack", "fullstack",
    "frontend", "front end", "react", "node", "javascript", "java", "sql", "api",
]

# drop listings that say they're tied to another country
BLOCKED_LOCATIONS = [
    "united states", "usa", "u.s.", "united kingdom", "uk", "canada",
    "australia", "europe", "germany", "france", "netherlands", "ireland",
]
# US listings often say "New York, NY" without naming the country
US_STATE_PATTERN = r",\s*(AL|AK|AZ|AR|CA|CO|CT|DE|FL|GA|HI|ID|IL|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY)\b"
