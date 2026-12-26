Technical Documentation

Healthcare Appointment Platform

1. Project Overview

The Healthcare Appointment Platform is a browser-based web application that allows patients to find doctors, book appointments, and manage their bookings.

2. Technology Used

- Python: Main programming language.
- Flask: Backend web framework.
- SQLite: Database management.
- HTML: Web page structure.
- CSS: Website styling and responsive layout.
- JavaScript: Frontend interactions.
- Gunicorn: Production application server.
- Render: Cloud deployment platform.

3. Application Architecture

The application follows a server-rendered architecture.

1. The user accesses the website through a browser.
2. Flask receives the user's request.
3. Flask processes the request and communicates with SQLite.
4. The application returns the appropriate HTML page.
5. The browser displays the result to the user.

4. Database

The project uses SQLite for storing application data.

The database file is located at:

"database/healthcare.db"

The application uses database records to support patient accounts, doctor information, and appointment management.

5. Main Application Modules

Homepage

- Displays the main introduction.
- Provides doctor and specialization search.

Authentication

- Supports patient signup and login.
- Uses password hashing.

Doctor Directory

- Displays available sample doctors.
- Supports doctor search.

Appointment Booking

- Allows patients to select a doctor.
- Provides available 30-minute time slots.
- Confirms the appointment.

Patient Dashboard

- Displays patient appointments.
- Provides appointment cancellation functionality.

6. Frontend Templates

The Flask application uses Jinja templates stored in the "templates/" directory.

Main templates include:

- "base.html"
- "index.html"
- "doctors.html"
- "booking.html"
- "booking_success.html"
- "login.html"
- "signup.html"
- "dashboard.html"

7. Deployment Configuration

The application is deployed using Render.

- Repository: GitHub
- Branch: "main"
- Build Command: "pip install -r requirements.txt"
- Start Command: "gunicorn app:app"
- HTTPS: Render deployment URL
- Automatic Deployment: Verified through a new GitHub commit.

8. Security Considerations

- Password hashing is used for patient authentication.
- A secret key is configured through an environment variable.
- Production deployment uses Gunicorn.

Additional security improvements, including CSRF protection and persistent production database storage, are recommended.

9. Conclusion

This project demonstrates the development and deployment of a Flask-based healthcare appointment application using SQLite and a responsive web interface.
