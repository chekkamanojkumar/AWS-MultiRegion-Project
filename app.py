
from flask import Flask, render_template, redirect, url_for, jsonify
import sqlite3
import os

app = Flask(__name__)

active_region = "Mumbai"
mumbai_status = True
singapore_status = True
replication_status = "Ready"
message = "System is running normally"


@app.route("/")
def home():
    return render_template(
        "index.html",
        active_region=active_region,
        mumbai_status=mumbai_status,
        singapore_status=singapore_status,
        replication_status=replication_status,
        message=message
    )


@app.route("/health")
def health():
    return jsonify({
        "Mumbai": "Healthy" if mumbai_status else "Down",
        "Singapore": "Healthy" if singapore_status else "Down",
        "Active Region": active_region,
        "Replication": replication_status
    })


@app.route("/failover", methods=["POST"])
def failover():
    global active_region, mumbai_status, message

    mumbai_status = False

    if singapore_status:
        active_region = "Singapore"
        message = "Mumbai is down. Singapore is now active."
    else:
        message = "Both regions are unavailable."

    return redirect(url_for("home"))


@app.route("/restore", methods=["POST"])
def restore():
    global active_region, mumbai_status, message

    mumbai_status = True
    active_region = "Mumbai"
    message = "Mumbai restored and is now active."

    return redirect(url_for("home"))


@app.route("/replicate", methods=["POST"])
def replicate():
    global replication_status, message

    source = "mumbai/data.db"
    destination = "singapore/data.db"

    try:
        if not os.path.exists(source) or not os.path.exists(destination):
            raise FileNotFoundError("Database files not found")

        with sqlite3.connect(source) as src:
            with sqlite3.connect(destination) as dst:
                src.backup(dst)

        replication_status = "Successful"
        message = "Database replication completed."

    except Exception as error:
        replication_status = "Failed"
        message = str(error)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
