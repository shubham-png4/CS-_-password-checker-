# CyberAware - Cyber Security Awareness Website

A beginner-friendly web app that teaches people about common cyber threats
(malware, viruses, phishing and more), gives safety tips, and has a quiz
whose scores are saved in a database.

**Problem statement:** Many users lack basic knowledge about cyber threats like malware and viruses.

## Features
- Threat library with meaning, real-life example and safety steps
- Safety tips page
- 8-question awareness quiz with explanations
- Scores saved in an SQLite database and shown on a Scores page

## Tech stack
Python 3, Flask, SQLite (built into Python), HTML, CSS

## How to run
1. Install Python 3 from python.org
2. Open a terminal in this folder and run: `pip install -r requirements.txt`
3. Run: `python app.py`
4. The website opens in your browser automatically (no address to type)

## Project files
- `app.py` - the Flask program (pages + database)
- `data.py` - threats, tips and quiz questions
- `templates/` - HTML pages
- `static/style.css` - design
- `scores.db` - created automatically on first run

## Future scope
Mobile app, more quiz levels, user login, a phishing-email simulator, multiple languages.
