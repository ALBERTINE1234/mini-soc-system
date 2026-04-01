# Mini SOC Monitoring System

Mini SOC ni project yo gukora **mini Security Operations Center (SOC)** system.  
Iyi system izakira logs, igenzure amakuru, imenye threats, kandi igaragaze kuri dashboard.

## Features
- Collect system logs
- Analyze logs
- Detect threats (e.g., Brute Force, Port Scanning, Privilege Abuse)
- REST API endpoints for logs
- Dashboard for monitoring

## Tech Stack
- Python 3.x
- Django 6
- Django REST Framework
- PostgreSQL or SQLite

## Endpoints
- `GET /api/logs-viewset/` – View all logs
- `POST /api/logs-viewset/` – Create log (auto-detect threat)
- `GET /api/logs-viewset/<id>/` – Retrieve one log
- `PUT /api/logs-viewset/<id>/` – Update log
- `DELETE /api/logs-viewset/<id>/` – Delete log
# Analyzer and Detector logic is implemented here