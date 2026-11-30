# Social Media Auto Poster (API-based)

## Description

An automated social media poster that publishes to Mastodon via its REST API.

It posts text immediately, or schedules posts for a future time, and records
every attempt to a history file. Scheduled posts run on APScheduler.

---

## What this project does

- Post text immediately to a Mastodon account
- Schedule a post for a future date/time (`YYYY-MM-DD HH:MM`)
- List all pending scheduled posts
- Remove a scheduled post by its id
- Start the scheduler loop so scheduled posts fire on their own

---

## Modules Used

- `pathlib` – Handles file and folder paths
- `json` – Reads and writes queue + history files
- `logging` – Records every attempt to a log file
- `argparse` – Parses command-line commands (subparsers)
- `os` / `python-dotenv` – Loads secrets from `.env`
- `datetime` – Parses and formats scheduled times
- `APScheduler` – Fires scheduled posts at the configured time
- `Mastodon.py` – HTTP wrapper for the Mastodon REST API

---

## Project Structure

```text
09_social_media_auto_poster/
├── main.py
├── config.py
├── api_client.py
├── poster.py
├── scheduler.py
├── storage.py
├── logger.py
├── data/
│   ├── queue.json
│   └── history.json
├── logs/
│   └── poster.log
├── requirements.txt
└── README.md
```

---

## How to Run

1. Post immediately:
```
python main.py post-now "Hello from my auto poster"
```
2. Schedule a post:
```
python main.py schedule "Good morning" --at "2026-01-01 09:00"
```
3. List pending posts:
```
python main.py list
```
4. Remove a post:
```
python main.py remove post_001
```
5. Start the scheduler loop (leave terminal running):
```
python main.py run
```
6. See help:
```
python main.py -h
python main.py post-now -h
```

**Note:** This is a beginner-level project.
