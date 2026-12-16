# OPD SUTRA — AI-Powered Patient Flow Management

**Tagline:** Know Your Turn, Save Your Time.

OPD SUTRA is a full-stack Python Flask + SQLite + SQLAlchemy web application for clinics and hospitals. It provides synchronized interfaces for Patients, Receptionists, Doctors, Clinic Administrators, and Waiting Room TV Displays.

## Key Features
- **Patient Portal (`/patient`)**: Book online tokens starting from `#101` daily, Indian 10-digit mobile validation, duplicate active booking prevention, live turn & estimated wait-time tracking, multilingual support (English, Marathi, Hindi), cancellation, and printable token slips.
- **Reception Dashboard (`/reception`)**: Register walk-in patients, search/filter by status or source (Online vs Walk-in), call/skip/cancel tokens, generate pre-filled WhatsApp/SMS links, export daily CSV reports, and archive & start a new OPD day.
- **Doctor Console (`/doctor`)**: Live consultation timer, Call Next Patient, Complete Consultation, upcoming & completed lists, and status controls (`In OPD`, `Emergency Duty`, `On Leave`).
- **Clinic TV Display (`/display`)**: Privacy-safe waiting room board with `NOW SERVING`, `NEXT THREE TOKENS`, doctor availability status, IST clock, fullscreen toggle, and audio chime + voice announcements.
- **Admin Panel & History (`/admin`, `/history`)**: Manage clinic profile, OPD timings, daily capacity, default consultation duration, staff user accounts (hashed passwords), QR posters (`qrcode` library), and Chart.js OPD trends.
- **Modular Wait-Time Prediction (`services/prediction_service.py`)**: Uses weighted historical consultation durations, queue depth, elapsed time, time-of-day load, and doctor availability. Clearly labeled as an estimate, structured cleanly for future ML model integration.
- **Multi-Device Real-Time Updates**: Powered by Flask-SocketIO (`queue_updated`) with polling fallback and shared SQLite persistence.

---

## Project Structure

```text
OPD_SUTRA/
├── app.py
├── config.py
├── models.py
├── requirements.txt
├── run.bat
├── .env.example
├── routes/
│   ├── auth.py
│   ├── patient.py
│   ├── reception.py
│   ├── doctor.py
│   ├── admin.py
│   └── display.py
├── services/
│   ├── queue_service.py
│   ├── prediction_service.py
│   ├── notification_service.py
│   └── qr_service.py
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── patient.html
│   ├── reception.html
│   ├── doctor.html
│   ├── admin.html
│   ├── display.html
│   └── history.html
├── static/
│   ├── css/style.css
│   ├── js/app.js
│   ├── js/queue.js
│   └── images/
├── tests/
│   └── test_opd_sutra.py
└── instance/
    └── .gitkeep
```

---

## Installation & Running Locally

### Option A: Windows One-Click (`run.bat`)
1. Install **Python 3.11+** from python.org (check *"Add Python to PATH"*).
2. Extract `OPD_SUTRA_COMPLETE_PROJECT.zip` and double-click `run.bat`.
3. Open `http://127.0.0.1:5000` in your browser.

### Option B: Manual Setup (Windows / macOS / Linux)
```bash
cd OPD_SUTRA
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

## Database Setup & First-Run Admin Account
- SQLite database tables are automatically created in `instance/opd_sutra.db` on startup.
- On your first visit, open `http://127.0.0.1:5000/setup` to create the Clinic Administrator username and password (hashed with PBKDF2-SHA256).
- Then sign in at `/admin` to add Receptionist and Doctor staff accounts.

## Running Automated Tests
```bash
pytest -v
```

## Production Deployment
For online deployment (Render, Railway, Fly.io, or Ubuntu VPS):
1. Set environment variables `SECRET_KEY` and optionally `DATABASE_URL` (PostgreSQL or persistent disk SQLite).
2. Run with Gunicorn + Eventlet:
```bash
gunicorn --worker-class eventlet -w 1 --bind 0.0.0.0:5000 app:app
```
