import os
import sqlite3
from datetime import date, datetime
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-development-key")
DB_PATH = os.path.join(app.root_path, "database", "healthcare.db")

DOCTORS = [
    (1, "Dr. Ananya Sharma", "Cardiologist", "MBBS, MD", "8 years", "Heart health and preventive care"),
    (2, "Dr. Rahul Das", "Dermatologist", "MBBS, MD", "6 years", "Skin, hair and general dermatology"),
    (3, "Dr. Priya Singh", "General Physician", "MBBS", "10 years", "General consultation and wellness"),
    (4, "Dr. Arjun Patel", "Orthopedic", "MBBS, MS", "9 years", "Bone, joint and mobility care"),
    (5, "Dr. Meera Nair", "Pediatrician", "MBBS, DCH", "7 years", "Child health and routine checkups"),
    (6, "Dr. Kabir Mohanty", "ENT Specialist", "MBBS, MS", "5 years", "Ear, nose and throat consultation"),
]

def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            specialization TEXT NOT NULL,
            qualification TEXT,
            experience TEXT,
            description TEXT
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            doctor_id INTEGER NOT NULL,
            appointment_date TEXT NOT NULL,
            appointment_time TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Confirmed',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id),
            FOREIGN KEY(doctor_id) REFERENCES doctors(id)
        )""")
        count = db.execute("SELECT COUNT(*) FROM doctors").fetchone()[0]
        if count == 0:
            db.executemany("""INSERT INTO doctors
                (id, name, specialization, qualification, experience, description)
                VALUES (?, ?, ?, ?, ?, ?)""", DOCTORS)

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "info")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter all details. Password must be at least 6 characters.", "error")
            return render_template("signup.html")
        try:
            with get_db() as db:
                cursor = db.execute("INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                                    (name, email, generate_password_hash(password)))
                session["user_id"] = cursor.lastrowid
                session["user_name"] = name
            return redirect(url_for("dashboard"))
        except sqlite3.IntegrityError:
            flash("This email is already registered. Please log in.", "error")
    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as db:
            user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            return redirect(url_for("dashboard"))
        flash("Email or password is incorrect.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))

@app.route("/doctors")
def doctors():
    search = request.args.get("search", "").strip()
    with get_db() as db:
        if search:
            rows = db.execute("""SELECT * FROM doctors
                WHERE name LIKE ? OR specialization LIKE ? ORDER BY name""",
                (f"%{search}%", f"%{search}%")).fetchall()
        else:
            rows = db.execute("SELECT * FROM doctors ORDER BY name").fetchall()
    return render_template("doctors.html", doctors=rows, search=search)

@app.route("/book/<int:doctor_id>", methods=["GET", "POST"])
@login_required
def book(doctor_id):
    with get_db() as db:
        doctor = db.execute("SELECT * FROM doctors WHERE id = ?", (doctor_id,)).fetchone()
    if not doctor:
        flash("Doctor not found.", "error")
        return redirect(url_for("doctors"))
    if request.method == "POST":
        selected_date = request.form.get("appointment_date", "")
        selected_time = request.form.get("appointment_time", "")
        try:
            parsed = date.fromisoformat(selected_date)
        except ValueError:
            parsed = None
        if not parsed or parsed < date.today() or not selected_time:
            flash("Please select a valid future date and an available time.", "error")
            return render_template("booking.html", doctor=doctor, min_date=date.today().isoformat())
        with get_db() as db:
            conflict = db.execute("""SELECT id FROM appointments
                WHERE doctor_id = ? AND appointment_date = ? AND appointment_time = ?""",
                (doctor_id, selected_date, selected_time)).fetchone()
            if conflict:
                flash("That slot is no longer available. Please choose another.", "error")
                return render_template("booking.html", doctor=doctor, min_date=date.today().isoformat())
            db.execute("""INSERT INTO appointments (user_id, doctor_id, appointment_date, appointment_time)
                VALUES (?, ?, ?, ?)""", (session["user_id"], doctor_id, selected_date, selected_time))
        return render_template("booking_success.html", doctor=doctor,
                               appointment_date=selected_date, appointment_time=selected_time)
    return render_template("booking.html", doctor=doctor, min_date=date.today().isoformat())

@app.route("/dashboard")
@login_required
def dashboard():
    with get_db() as db:
        appointments = db.execute("""SELECT a.*, d.name AS doctor_name, d.specialization
            FROM appointments a JOIN doctors d ON a.doctor_id = d.id
            WHERE a.user_id = ? ORDER BY a.appointment_date, a.appointment_time""",
            (session["user_id"],)).fetchall()
    return render_template("dashboard.html", appointments=appointments)

@app.route("/cancel/<int:appointment_id>", methods=["POST"])
@login_required
def cancel_appointment(appointment_id):
    with get_db() as db:
        db.execute("DELETE FROM appointments WHERE id = ? AND user_id = ?",
                   (appointment_id, session["user_id"]))
    flash("Appointment cancelled.", "info")
    return redirect(url_for("dashboard"))

@app.context_processor
def inject_user():
    return {"current_user": session.get("user_name")}

init_db()

if __name__ == "__main__":
    app.run(debug=False)
