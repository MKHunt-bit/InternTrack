import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from database import initialize_database

app = Flask(__name__)

initialize_database()

@app.route("/", methods=["GET", "POST"])
def home():
    connection = sqlite3.connect("internships.db")
    connection.row_factory =sqlite3.Row

    cursor = connection.cursor()
    if request.method == "POST":
        print("FORM SUBMITTED!")
        
        company = request.form["company"].strip()
        position = request.form["position"].strip()
        status = request.form["status"].strip()

        if company and position and status:
            cursor.execute(
                "INSERT INTO applications (company, position, status) VALUES (?, ?, ?)",
                (company, position, status)
            )
            connection.commit()
    
    cursor.execute("SELECT * FROM applications")
    applications = cursor.fetchall()
    connection.close()

    return render_template(
        "index.html",
        applications=applications
    )

@app.route("/update/<int:application_id>", methods=["POST"])
def update_status(application_id):
    new_status = request.form["status"]

    allowed_statuses = [
        "Applied",
        "Interviewing",
        "Offer",
        "Rejected",
        "Pending"
    ]

    if new_status not in allowed_statuses:
        return "Invalid application status", 400    

    connection = sqlite3.connect("internships.db")
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE applications SET status = ? WHERE id = ?",
        (new_status, application_id)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("home"))

@app.route("/delete/<int:application_id>", methods=["POST"])
def delete_application(application_id):

    connection = sqlite3.connect("internships.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (application_id,)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)

