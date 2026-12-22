from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "Healthcare Appointment Platform"

if __name__ == "__main__":
    app.run(debug=True)
