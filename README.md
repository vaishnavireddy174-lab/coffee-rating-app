# Coffee Rating Application

A web-based Coffee Rating Application that allows users to view six different coffees and vote for their favourites. It is built for users who want a simple way to rate and compare coffee choices.

![Coffee Rating Screenshot](starter/screenshot.png)

## Built with

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript (Fetch API)

## Run it on your computer

Requirements: Python 3.10 or newer.

### Windows (PowerShell)

```powershell
cd starter
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```

### macOS / Linux

```bash
cd starter
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Open http://127.0.0.1:5000 in your browser.

## API

| Method | Path | What it does |
|---|---|---|
| GET | `/items` | Returns all coffees with their vote counts |
| POST | `/items/<id>/vote` | Adds one vote; returns 404 if the coffee does not exist |

## How I tested it

I tested the application using the provided `check_votes.py` script.

**Test results:**

- Initial tests: 7 passed, 0 failed.
- Restart tests: 2 passed, 0 failed.
- Total: 9 passed, 0 failed.

The tests verified:
- 100 simultaneous votes were successfully processed.
- All votes were counted correctly.
- Invalid coffee IDs returned HTTP 404.
- Votes remained saved after restarting the server.

## Project structure

```text
virtualworks-full-stack-development-task-3/
│
├── starter/
│   ├── app.py
│   ├── coffee.db
│   ├── schema.sql
│   ├── requirements.txt
│   └── static/
│       ├── index.html
│       ├── app.js
│       ├── style.css
│       └── icons/
│
├── check_votes.py
├── coffees.json
├── atomic_updates.md
├── lost_update.png
└── README.md
```

## What I learned

- How to build a web application using Flask.
- How to create and manage a SQLite database.
- How to use JavaScript Fetch API to communicate with backend APIs.
- How to handle POST and GET requests.
- How to prevent lost updates during simultaneous voting.
- How to test API endpoints and verify database persistence.

## Credits

- VirtualWorks: Starter project, coffee icons, schema, and testing script.
- Flask: Python web framework.
- SQLite: Database management system.
