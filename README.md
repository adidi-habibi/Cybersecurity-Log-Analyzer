# SentinelLog | Cybersecurity Log Analyzer

A local Python/Flask portfolio application for analyzing simulated authentication events. It supports text uploads, event search, severity filtering, CSV reporting and a dashboard.

## Detection logic
Five or more failed logins from the same IP within a rolling five-minute window generate a high-severity alert. This is a heuristic, not proof of an attack. Denied access and other failed logins are medium severity. Successful logins are informational. Invalid lines are counted and skipped.

## Run on Windows
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe app.py
```
Open http://127.0.0.1:5000. The demo loads automatically.

## Input format
Each line uses `YYYY-MM-DDTHH:MM:SS ACTION USER IP`, with ACTION equal to FAIL, SUCCESS or DENIED. Use consistent UTC timestamps. Example: `2026-12-13T10:00:00 FAIL demo 192.0.2.10`.

## Limitations
Local demonstration only; no authentication, persistent storage, live ingestion or native syslog parser. Uploads are limited to 1 MiB. Use synthetic logs only. CSV export contains all analyzed events, not just the filtered view.

## Technologies
Python, Flask, HTML, CSS, JavaScript, pytest.
## Application Screenshots

### Security Dashboard
![Dashboard](screenshots/dashboard.png)

### Brute-Force Threat Detection
![Threat Detection](screenshots/threat-detection.png)
