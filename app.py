# app.py - Cyber Security Awareness Website (Flask + SQLite)
import sqlite3
import threading
import webbrowser
from datetime import datetime
from flask import Flask, render_template, request

from data import THREATS, TIPS, QUESTIONS

app = Flask(__name__)
DB_FILE = "scores.db"


def get_connection():
    return sqlite3.connect(DB_FILE)


def create_table():
    """Make the scores table the first time the app runs."""
    conn = get_connection()
    conn.execute(
        """CREATE TABLE IF NOT EXISTS scores (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               score INTEGER NOT NULL,
               total INTEGER NOT NULL,
               taken_on TEXT NOT NULL
           )"""
    )
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html", threat_count=len(THREATS))


@app.route("/threats")
def threats():
    return render_template("threats.html", threats=THREATS)


@app.route("/tips")
def tips():
    return render_template("tips.html", tips=TIPS)


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "GET":
        return render_template("quiz.html", questions=QUESTIONS)

    # POST: the user pressed "Submit answers"
    name = request.form.get("name", "").strip()[:30] or "Anonymous"
    results = []
    score = 0
    for number, question in enumerate(QUESTIONS):
        chosen = request.form.get("q" + str(number))
        correct = chosen == str(question["answer"])
        if correct:
            score += 1
        results.append({
            "q": question["q"],
            "your_answer": question["options"][int(chosen)] if chosen is not None else "No answer",
            "right_answer": question["options"][question["answer"]],
            "why": question["why"],
            "correct": correct,
        })

    conn = get_connection()
    conn.execute(
        "INSERT INTO scores (name, score, total, taken_on) VALUES (?, ?, ?, ?)",
        (name, score, len(QUESTIONS), datetime.now().strftime("%d-%m-%Y %H:%M")),
    )
    conn.commit()
    conn.close()
    return render_template("result.html", name=name, score=score, total=len(QUESTIONS), results=results)


@app.route("/scores")
def scores():
    conn = get_connection()
    rows = conn.execute(
        "SELECT name, score, total, taken_on FROM scores ORDER BY score DESC, id DESC LIMIT 20"
    ).fetchall()
    conn.close()
    return render_template("scores.html", rows=rows)


create_table()

if __name__ == "__main__":
    # Open the website in your browser automatically, 1 second after starting
    threading.Timer(1, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    print("CyberAware is running. Close this window or press Ctrl+C to stop.")
    app.run(debug=False)
