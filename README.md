Healthcare Appointment Platform

A browser-based healthcare appointment platform developed using Python Flask, SQLite, HTML, CSS, and JavaScript.

Live Demo

Live Website: https://healthcare-appointment-platform-eiby.onrender.com/

GitHub Repository: https://github.com/SonaliBehera-IT/Healthcare-Appointment-Platform

Project Features

- Homepage with doctor and specialization search.
- Patient registration and login with password hashing.
- Doctor directory with search functionality.
- Three-step appointment booking process.
- Predefined 30-minute appointment slots.
- Patient dashboard to view and cancel appointments.
- Responsive layout for desktop, tablet, and mobile.

Technology Stack

Component| Technology
Frontend| HTML, CSS, JavaScript
Backend| Python Flask
Database| SQLite
Deployment| Render
Production Server| Gunicorn
Version Control| Git and GitHub

Project Structure

Healthcare-Appointment-Platform/
├── app.py
├── requirements.txt
├── Procfile
├── README.md
├── templates/
├── static/
├── data/
└── database/

Installation and Local Setup

1. Install Python 3.10 or later.

2. Open the project folder in a terminal.

3. Create a virtual environment:
   
   "python -m venv .venv"

4. Activate it on Windows:
   
   ".venv\Scripts\activate"

5. Install dependencies:
   
   "pip install -r requirements.txt"

6. Run the application:
   
   "python app.py"

7. Open "http://127.0.0.1:5000" in your browser.

The SQLite database is initialized by the application.

Appointment Booking Workflow

1. Find and select a doctor.
2. Choose an available date and time.
3. Confirm the appointment.
4. View the appointment on the patient dashboard.

Design System

- Primary Color: "#1F4E78"
- Secondary Color: "#2E5C8A"
- Typography: Helvetica / Arial
- Spacing: 8px, 16px, 24px
- Design Status: MINIMAL (enhancements later)

Deployment

The application is deployed on Render and connected to the GitHub "main" branch.

- Hosting Platform: Render
- Production Server: Gunicorn
- HTTPS: Enabled through the Render HTTPS URL.
- Automatic Deployment: Verified after a new commit was pushed to the "main" branch.

Testing

The following main workflows were tested on the deployed website:

- Homepage loading.
- Doctor directory.
- Patient signup and login.
- Appointment booking.
- Patient dashboard.
- Automatic deployment after a GitHub commit.

Limitations and Future Improvements

This is an educational prototype and is not connected to a real clinic or medical records service.

Future improvements may include:

- CSRF protection.
- Stronger production security.
- Persistent production database storage.
- Real doctor and clinic integration.
- Email and appointment notifications.

Developer

Name: Sonali Behera

Project: Healthcare Appointment Platform

Repository: SonaliBehera-IT/Healthcare-Appointment-Platform
