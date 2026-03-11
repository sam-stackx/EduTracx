from flask import Flask, render_template, request, redirect, session, send_file
import sqlite3
import pandas as pd

app = Flask(__name__)
app.secret_key = "edutracx_secret"


# =========================================
# DATABASE CONNECTION
# =========================================

def connect():
    return sqlite3.connect("database.db")


# =========================================
# AUTHENTICATION ROUTES
# =========================================

# Login Page
@app.route("/", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        con = connect()
        cur = con.cursor()

        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username,password))
        user = cur.fetchone()

        if user:
            session["user"] = username
            return redirect("/dashboard")

    return render_template("login.html")


# Signup Page
@app.route("/signup", methods=["GET","POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        con = connect()
        cur = con.cursor()

        cur.execute("INSERT INTO users(username,password) VALUES(?,?)",(username,password))
        con.commit()

        return redirect("/")

    return render_template("signup.html")


# =========================================
# DASHBOARD
# =========================================

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    return render_template("dashboard.html")


# =========================================
# ATTENDANCE MODULE
# =========================================

# Attendance Page
@app.route("/attendance")
def attendance():

    if "user" not in session:
        return redirect("/")

    return render_template("attendance.html")


# Save Attendance
@app.route("/save_attendance", methods=["POST"])
def save_attendance():

    dept = request.form["dept"]
    year = request.form["year"]
    date = request.form["date"]
    hour = request.form["hour"]
    teacher = request.form["teacher"]
    roll = request.form["roll"]
    name = request.form["name"]
    status = request.form["status"]

    con = connect()
    cur = con.cursor()

    cur.execute("""
    INSERT INTO attendance
    (dept,year,date,hour,teacher,roll,name,status)
    VALUES (?,?,?,?,?,?,?,?)
    """,(dept,year,date,hour,teacher,roll,name,status))

    con.commit()

    return redirect("/attendance")


# Export Attendance Excel
@app.route("/export_attendance")
def export_attendance():

    con = connect()

    df = pd.read_sql_query("SELECT * FROM attendance", con)

    file = "exports/attendance.xlsx"
    df.to_excel(file, index=False)

    return send_file(file, as_attachment=True)


# =========================================
# ATTENDANCE HISTORY
# =========================================

@app.route("/history")
def history():

    if "user" not in session:
        return redirect("/")

    con = connect()
    cur = con.cursor()

    cur.execute("SELECT * FROM attendance ORDER BY date DESC")
    records = cur.fetchall()

    return render_template("history.html", records=records)


# =========================================
# ACADEMIC PERFORMANCE MODULE
# =========================================

# Performance Page
@app.route("/performance")
def performance():

    if "user" not in session:
        return redirect("/")

    return render_template("performance.html")

@app.route('/add_student', methods=['POST'])
def add_student():

    roll = request.form.get('roll')
    name = request.form.get('name')
    cia1 = request.form.get('cia1')
    cia2 = request.form.get('cia2')
    model = request.form.get('model')
    semester = request.form.get('semester')

    print("Roll:", roll)
    print("Name:", name)
    print("CIA1:", cia1)
    print("CIA2:", cia2)
    print("Model:", model)
    print("Semester:", semester)

    return render_template("performance.html")

# Save Marks
@app.route("/save_marks", methods=["POST"])
def save_marks():

    dept = request.form["dept"]
    year = request.form["year"]
    roll = request.form["roll"]
    name = request.form["name"]
    cia1 = request.form["cia1"]
    cia2 = request.form["cia2"]
    model = request.form["model"]
    semester = request.form["semester"]

    con = connect()
    cur = con.cursor()

    cur.execute("""
    INSERT INTO marks
    (dept,year,roll,name,cia1,cia2,model,semester)
    VALUES (?,?,?,?,?,?,?,?)
    """,(dept,year,roll,name,cia1,cia2,model,semester))

    con.commit()

    return redirect("/performance")


# =========================================
# SETTINGS PANEL
# =========================================

# Settings Page
@app.route("/settings")
def settings():

    if "user" not in session:
        return redirect("/")

    return render_template("settings.html")


# Delete Account
@app.route("/delete_account")
def delete_account():

    if "user" not in session:
        return redirect("/")

    username = session["user"]

    con = connect()
    cur = con.cursor()

    cur.execute("DELETE FROM users WHERE username=?", (username,))
    con.commit()

    session.clear()

    return redirect("/")


# Attendance Percentage Export
@app.route("/attendance_percentage")
def attendance_percentage():

    con = connect()

    query = """
    SELECT roll, name,
    SUM(CASE WHEN status='Present' THEN 1 ELSE 0 END)*100.0/COUNT(*) as percentage
    FROM attendance
    GROUP BY roll, name
    """

    df = pd.read_sql_query(query, con)

    file = "exports/attendance_percentage.xlsx"
    df.to_excel(file, index=False)

    return send_file(file, as_attachment=True)


# =========================================
# LOGOUT
# =========================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# =========================================
# RUN SERVER
# =========================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)