from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ---------------- DATABASE ----------------
def get_db():
    conn = sqlite3.connect("doubts.db")
    conn.row_factory = sqlite3.Row
    return conn


# Create table automatically if not exists
def create_table():
    conn = get_db()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS doubts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        description TEXT,
        status TEXT
    )
    """)
    conn.commit()
    conn.close()

create_table()


# ---------------- HOME ----------------
@app.route("/")
def home():
    return redirect(url_for("view_doubts"))


# ---------------- ADD DOUBT ----------------
@app.route("/add", methods=["POST"])
def add():
    subject = request.form["subject"]
    description = request.form["description"]

    conn = get_db()
    conn.execute(
        "INSERT INTO doubts(subject, description, status) VALUES (?,?,?)",
        (subject, description, "Pending")
    )
    conn.commit()
    conn.close()

    return redirect(url_for("view_doubts"))


# ---------------- VIEW DOUBTS ----------------
@app.route("/view_doubts")
def view_doubts():
    conn = get_db()
    doubts = conn.execute("SELECT * FROM doubts").fetchall()
    conn.close()

    return render_template("view_doubts.html", doubts=doubts)


# ---------------- MARK SOLVED ----------------
@app.route("/solve", methods=["POST"])
def solve():
    id = request.form["id"]

    conn = get_db()
    conn.execute("UPDATE doubts SET status='Solved' WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("view_doubts"))


# ---------------- DELETE DOUBT ----------------
@app.route("/delete", methods=["POST"])
def delete():
    id = request.form["id"]

    conn = get_db()
    conn.execute("DELETE FROM doubts WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("view_doubts"))


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0")