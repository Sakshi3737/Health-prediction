from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Database Setup
def init_db():
    conn = sqlite3.connect("health.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        dob TEXT,
        email TEXT,
        glucose REAL,
        haemoglobin REAL,
        cholesterol REAL,
        remarks TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# Simple AI Prediction Logic
def predict_health(glucose, haemoglobin, cholesterol):
    risk = []

    if glucose > 140:
        risk.append("High Glucose (Diabetes Risk)")

    if haemoglobin < 12:
        risk.append("Low Haemoglobin (Anemia Risk)")

    if cholesterol > 200:
        risk.append("High Cholesterol (Heart Disease Risk)")

    if not risk:
        return "Healthy"

    return ", ".join(risk)


@app.route("/")
def index():
    conn = sqlite3.connect("health.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM patients")
    data = cur.fetchall()

    conn.close()
    return render_template("index.html", data=data)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":

        name = request.form["name"]
        dob = request.form["dob"]
        email = request.form["email"]
        glucose = float(request.form["glucose"])
        haemoglobin = float(request.form["haemoglobin"])
        cholesterol = float(request.form["cholesterol"])

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        conn = sqlite3.connect("health.db")
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO patients
        (name,dob,email,glucose,haemoglobin,cholesterol,remarks)
        VALUES (?,?,?,?,?,?,?)
        """,
        (
            name,dob,email,
            glucose,haemoglobin,
            cholesterol,remarks
        ))

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    conn = sqlite3.connect("health.db")
    cur = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        dob = request.form["dob"]
        email = request.form["email"]
        glucose = float(request.form["glucose"])
        haemoglobin = float(request.form["haemoglobin"])
        cholesterol = float(request.form["cholesterol"])

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        cur.execute("""
        UPDATE patients
        SET name=?,dob=?,email=?,
        glucose=?,haemoglobin=?,
        cholesterol=?,remarks=?
        WHERE id=?
        """,
        (
            name,dob,email,
            glucose,haemoglobin,
            cholesterol,remarks,id
        ))

        conn.commit()
        conn.close()

        return redirect("/")

    cur.execute("SELECT * FROM patients WHERE id=?", (id,))
    patient = cur.fetchone()

    conn.close()

    return render_template("edit.html", patient=patient)


@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("health.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM patients WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
