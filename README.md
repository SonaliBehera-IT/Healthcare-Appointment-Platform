# Healthcare Appointment Platform

A browser-based healthcare appointment prototype built with Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Functional homepage with doctor/specialization search
- Patient signup and login with password hashing
- Doctor directory with search
- Three-stage booking concept: select doctor, choose a time, confirm
- 30-minute appointment slots between 9:00 AM and 5:00 PM
- Patient dashboard to view or cancel appointments
- Responsive layout for desktop, tablet and mobile

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create a virtual environment (recommended): `python -m venv .venv`
4. Activate it on Windows: `.venv\\Scripts\\activate`
5. Install dependencies: `pip install -r requirements.txt`
6. Start the app: `python app.py`
7. Open `http://127.0.0.1:5000` in your browser.

The SQLite database is created automatically in `database/healthcare.db` on first run.

## Project structure
```text
Healthcare-Appointment-Platform/
├── app.py
├── requirements.txt
├── README.md
├── templates/
├── static/
│   ├── css/style.css
│   └── js/main.js
├── data/
└── database/
```

## Design system
- Primary: `#1F4E78`
- Secondary: `#2E5C8A`
- Typography: Helvetica / Arial
- Spacing: 8px, 16px, 24px
- Guide status: MINIMAL (enhancements later)

## Prototype notes
This is an educational prototype. Sample doctors and appointment slots are demonstration data. It is not connected to a real clinic or medical records service. Before public deployment, configure a strong secret key, add CSRF protection, validate scheduling rules on the server, and use production hosting settings.
