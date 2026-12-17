
from flask import Flask, render_template, request, redirect, flash
import sqlite3
from datetime import date

app = Flask(__name__)
app.secret_key = "job-tracker-secret-key"


def get_db_connection():
    conn = sqlite3.connect("jobs.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        company = request.form.get("company")
        role = request.form.get("role")
        applied_date = request.form.get("date")
        status = request.form.get("status")

        conn = get_db_connection()

        conn.execute(
            "INSERT INTO jobs (company, role, date, status) VALUES (?, ?, ?, ?)",
            (company, role, applied_date, status)
        )

        conn.commit()
        conn.close()

        flash("Job Application Added Successfully!", "success")

        return redirect("/")

    conn = get_db_connection()

    jobs = conn.execute(
        "SELECT * FROM jobs ORDER BY id DESC"
    ).fetchall()

    total_jobs = conn.execute(
        "SELECT COUNT(*) FROM jobs"
    ).fetchone()[0]

    applied_count = conn.execute(
        "SELECT COUNT(*) FROM jobs WHERE status = 'Applied'"
    ).fetchone()[0]

    interview_count = conn.execute(
        "SELECT COUNT(*) FROM jobs WHERE status = 'Interview'"
    ).fetchone()[0]

    selected_count = conn.execute(
        "SELECT COUNT(*) FROM jobs WHERE status = 'Selected'"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        jobs=jobs,
        total_jobs=total_jobs,
        applied_count=applied_count,
        interview_count=interview_count,
        selected_count=selected_count,
        today=date.today().isoformat()
    )


@app.route("/delete/<int:job_id>")
def delete_job(job_id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM jobs WHERE id = ?",
        (job_id,)
    )

    conn.commit()
    conn.close()

    flash("Job Application Deleted Successfully!", "success")

    return redirect("/")


@app.route("/edit/<int:job_id>", methods=["GET", "POST"])
def edit_job(job_id):

    conn = get_db_connection()

    job = conn.execute(
        "SELECT * FROM jobs WHERE id = ?", (job_id,)
    ).fetchone()

    if job is None:
        conn.close()
        return redirect("/")

    if request.method == "POST":
        company = request.form.get("company")
        role = request.form.get("role")
        applied_date = request.form.get("date")
        status = request.form.get("status")

        conn.execute("""
            UPDATE jobs
            SET company = ?, role = ?, date = ?, status = ?
            WHERE id = ?
        """, (company, role, applied_date, status, job_id))

        conn.commit()
        conn.close()

        flash("Job Application Updated Successfully!", "success")

        return redirect("/")

    conn.close()

    return render_template("edit.html", job=job)


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
