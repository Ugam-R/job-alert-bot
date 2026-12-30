# 🚀 Job Alert Bot

An automated job discovery and alert system that collects internship and entry-level job listings from multiple public job boards, filters relevant opportunities, removes duplicates, and delivers matching jobs directly to Telegram.

Built with **Python, FastAPI, SQLite, and GitHub Actions**.

## ✨ Features

- **Multi-source job fetching** – Collects listings from Adzuna India, RemoteOK, and Remotive.
- **Automatic deduplication** – Prevents the same job from being stored or sent multiple times.
- **Smart filtering** – Matches internship roles and relevant technical skills while filtering unwanted locations.
- **Telegram notifications** – Sends matching job opportunities directly to Telegram.
- **Local database** – Stores job listings using SQLite.
- **REST API** – Provides access to stored job listings through FastAPI.
- **Daily automation** – Uses GitHub Actions to fetch and process new listings automatically.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| FastAPI | REST API |
| SQLite | Job storage |
| Telegram Bot API | Notifications |
| GitHub Actions | Scheduled automation |
| Adzuna, RemoteOK, Remotive | Job sources |

## 📁 Project Structure

```text
job-alert-bot/
│
├── app/
│   ├── sources.py       # Fetches and normalizes job listings
│   ├── dedupe.py        # Prevents duplicate job entries
│   ├── db.py            # SQLite database operations
│   ├── ingest.py        # Fetches and stores new jobs
│   ├── digest.py        # Filters jobs and sends Telegram alerts
│   ├── main.py          # FastAPI application
│   └── config.py        # Application configuration
│
├── .github/
│   └── workflows/
│       └── daily.yml    # Daily GitHub Actions workflow
│
├── jobs.db              # SQLite database
├── .env                 # Environment variables (not committed)
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/job-alert-bot.git
cd job-alert-bot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
TELEGRAM_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_telegram_chat_id

ADZUNA_APP_ID=your_adzuna_app_id
ADZUNA_APP_KEY=your_adzuna_app_key
```

- Get a Telegram bot token from [@BotFather](https://t.me/BotFather).
- Get your Telegram chat ID using a Telegram ID bot.
- Get Adzuna API credentials from [Adzuna Developer](https://developer.adzuna.com/).

## ▶️ Running the Application

### Fetch new job listings

```bash
python -m app.ingest
```

Fetches listings from configured sources, checks for duplicates, and saves new jobs to the database.

### Send Telegram job alerts

```bash
python -m app.digest
```

Filters newly collected jobs and sends matching opportunities to Telegram.

### Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

View job listings at:

`http://127.0.0.1:8000/jobs`

### Run tests

```bash
pytest
```

## 🤖 Automated Daily Execution

The project uses **GitHub Actions** to automatically execute the job collection and notification process.

The scheduled workflow:

1. Fetches new listings from configured job sources.
2. Checks for previously stored jobs.
3. Filters relevant opportunities.
4. Sends matching jobs to Telegram.
5. Commits the updated database so previously processed jobs aren't sent again.

**Schedule:** Every day at 9:00 AM IST.

### GitHub Actions Setup

Configure the following repository secrets:

`Settings → Secrets and variables → Actions`

| Secret | Description |
|---|---|
| `TELEGRAM_TOKEN` | Telegram bot token |
| `TELEGRAM_CHAT_ID` | Telegram chat ID |
| `ADZUNA_APP_ID` | Adzuna application ID |
| `ADZUNA_APP_KEY` | Adzuna application key |

Also enable repository write permissions:

`Settings → Actions → General → Workflow permissions → Read and write permissions`

To test the workflow manually:

`Actions → daily digest → Run workflow`

## 🔒 Security

- API credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- GitHub Actions secrets are used for automated execution.
- Never commit API keys, bot tokens, or other sensitive credentials.

## 🎯 Project Goal

The goal of this project is to simplify job discovery by automating the process of finding relevant opportunities, filtering unnecessary listings, and delivering useful job alerts without manually checking multiple job boards.

---

**Built with Python 🐍**
