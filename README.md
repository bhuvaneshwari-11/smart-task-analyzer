# Smart Task Analyzer - Internship Assignment (Completed)
This repository contains a completed implementation of the Smart Task Analyzer assignment (Django backend + plain HTML/JS frontend).

## What's included
- `backend/` - Django project + `tasks` app
  - API endpoints:
    - `POST /api/tasks/analyze/` — Accepts **raw JSON array** of tasks and returns scored & sorted list
    - `GET  /api/tasks/suggest/?tasks=<json-array>` — (simple example) returns top 3 suggestions (optional)
  - `scoring.py` - priority scoring algorithm with unit tests
  - `requirements.txt` inside root lists dependencies
- `frontend/` - static HTML/CSS/JS (index.html, styles.css, script.js)
  - UI to add tasks or paste JSON and call the backend

## How to run (locally)
1. Create a Python virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # linux / mac
   venv\Scripts\activate    # windows
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations and start Django server:
   ```bash
   cd backend
   python manage.py migrate
   python manage.py runserver
   ```
4. Open `frontend/index.html` in a browser (or serve it via `live-server`) and use the Analyze button.
   - The frontend expects the backend at `http://127.0.0.1:8000/api/tasks/analyze/`.
   - If using CORS, `corsheaders` is already in settings.

## Notes
- The backend expects a **raw JSON array** as POST body (not wrapped in `{ "tasks": [...] }`).
- See `backend/tasks/scoring.py` for the algorithm and `backend/tasks/tests.py` for unit tests.
- This is a self-contained example prepared for the internship assignment. Feel free to modify weights or UI styling as needed.
