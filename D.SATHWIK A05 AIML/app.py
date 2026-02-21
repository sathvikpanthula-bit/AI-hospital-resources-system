from flask import Flask, render_template, request, redirect
import sqlite3
import os
import smtplib
from email.mime.text import MIMEText




app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "hospital_system.db")


# ================= EMAIL FUNCTION =================
def send_alert_email(name, percent, item_type):
    sender_email = "dasarisathwik27@gmail.com"
    receiver_email = "nivaslingampalli628@gmail.com"
    app_password = "mfch akmi tusa hjks" 

    subject = f"⚠ WARNING {item_type} Alert"
    body = f"""
{item_type}: {name}
Available Percentage: {percent}%

Immediate attention required.
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, app_password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
        print(f" Email sent for {item_type}: {name}")
    except Exception as e:
        print(" Email error:", e)


# ================= DATABASE INIT =================
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        total INTEGER,
        available INTEGER,
        alert_sent INTEGER DEFAULT 0
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medicines (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        total INTEGER,
        available INTEGER,
        alert_sent INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ================= HOME =================
@app.route("/")
def home():
    return render_template("home.html")


# ================= ADD RESOURCE =================
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form.get("name")
        total = request.form.get("total")
        available = request.form.get("available")

        if name and total and available:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO resources (name, total, available) VALUES (?, ?, ?)",
                (name, int(total), int(available))
            )
            conn.commit()
            conn.close()

        return redirect("/dashboard")

    return render_template("add_resource.html")


# ================= EDIT RESOURCE =================
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if request.method == "POST":
        total = request.form.get("total")
        available = request.form.get("available")

        if total and available:
            cursor.execute("""
                UPDATE resources
                SET total=?, available=?, alert_sent=0
                WHERE id=?
            """, (int(total), int(available), id))

            conn.commit()
            conn.close()
            return redirect("/dashboard")

    cursor.execute("SELECT * FROM resources WHERE id=?", (id,))
    resource = cursor.fetchone()
    conn.close()

    return render_template("edit_resource.html", resource=resource)


# ================= ADD MEDICINE =================
@app.route("/add_medicine", methods=["GET", "POST"])
def add_medicine():
    if request.method == "POST":
        name = request.form.get("name")
        total = request.form.get("total")
        available = request.form.get("available")

        if name and total and available:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO medicines (name, total, available) VALUES (?, ?, ?)",
                (name, int(total), int(available))
            )
            conn.commit()
            conn.close()

        return redirect("/dashboard")

    return render_template("add_medicine.html")


# ================= EDIT MEDICINE =================
@app.route("/edit_medicine/<int:id>", methods=["GET", "POST"])
def edit_medicine(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if request.method == "POST":
        total = request.form.get("total")
        available = request.form.get("available")

        if total and available:
            cursor.execute("""
                UPDATE medicines
                SET total=?, available=?, alert_sent=0
                WHERE id=?
            """, (int(total), int(available), id))

            conn.commit()
            conn.close()
            return redirect("/dashboard")

    cursor.execute("SELECT * FROM medicines WHERE id=?", (id,))
    medicine = cursor.fetchone()
    conn.close()

    return render_template("edit_medicine.html", medicine=medicine)


# ================= DASHBOARD =================
@app.route("/dashboard")
def dashboard():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM resources")
    resource_rows = cursor.fetchall()

    cursor.execute("SELECT * FROM medicines")
    medicine_rows = cursor.fetchall()

    resources = []
    medicines = []

    # ---------- RESOURCE LOGIC ----------
    for r in resource_rows:
        percent = (r[3] / r[2]) * 100 if r[2] > 0 else 0
        percent = round(min(percent, 100), 2)

        status = "NORMAL"

        if percent < 20:
            status = "WARNING"
            if r[4] == 0:
                send_alert_email(r[1], percent, "Resource")
                cursor.execute("UPDATE resources SET alert_sent=1 WHERE id=?", (r[0],))
                conn.commit()
        elif percent < 40:
            status = "WARNING"

        resources.append({
            "id": r[0],
            "name": r[1],
            "total": r[2],
            "available": r[3],
            "percent": percent,
            "status": status
        })

    # ---------- MEDICINE LOGIC ----------
    for m in medicine_rows:
        percent = (m[3] / m[2]) * 100 if m[2] > 0 else 0
        percent = round(min(percent, 100), 2)

        status = "NORMAL"

        if percent < 20:
            status = "CRITICAL"
            if m[4] == 0:
                send_alert_email(m[1], percent, "Medicine")
                cursor.execute("UPDATE medicines SET alert_sent=1 WHERE id=?", (m[0],))
                conn.commit()
        elif percent < 40:
            status = "WARNING"

        medicines.append({
            "id": m[0],
            "name": m[1],
            "total": m[2],
            "available": m[3],
            "percent": percent,
            "status": status
        })
        

    conn.close()

    return render_template("dashboard.html",
                           resources=resources,
                           medicines=medicines)


if __name__ == "__main__":
    app.run(debug=True)