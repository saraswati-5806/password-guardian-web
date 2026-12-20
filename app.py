import math
import re
import sqlite3
from datetime import datetime
from pathlib import Path
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_PATH = Path("audit_log.db")

COMMON_PASSWORDS = {
    "123456", "password", "123456789", "12345678", "12345",
    "qwerty", "abc123", "111111", "password1", "admin", "letmein",
    "welcome", "monkey", "dragon", "iloveyou", "india123", "pass@123"
}


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            checked_at TEXT NOT NULL,
            length INTEGER NOT NULL,
            score INTEGER NOT NULL,
            rating TEXT NOT NULL,
            entropy_bits REAL NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def analyze_password(pwd: str) -> dict:
    length = len(pwd)
    has_lower = bool(re.search(r"[a-z]", pwd))
    has_upper = bool(re.search(r"[A-Z]", pwd))
    has_digit = bool(re.search(r"\d", pwd))
    has_special = bool(re.search(r"[^A-Za-z0-9]", pwd))

    charset = (
        (26 if has_lower else 0)
        + (26 if has_upper else 0)
        + (10 if has_digit else 0)
        + (32 if has_special else 0)
    )
    entropy = round(length * math.log2(charset), 1) if (length > 0 and charset > 0) else 0.0

    score = 0
    tips = []

    if length >= 12:
        score += 30
    elif length >= 8:
        score += 18
        tips.append("Increase length to at least 12 characters.")
    else:
        tips.append("Use at least 12 characters; short passwords crack fast.")

    if has_lower:
        score += 15
    else:
        tips.append("Add lowercase letters (a-z).")

    if has_upper:
        score += 15
    else:
        tips.append("Add uppercase letters (A-Z).")

    if has_digit:
        score += 15
    else:
        tips.append("Include numbers (0-9).")

    if has_special:
        score += 20
    else:
        tips.append("Include special symbols (!@#$%^&*).")

    if pwd.lower() in COMMON_PASSWORDS:
        score = min(score, 15)
        tips.insert(0, "This is a commonly leaked password. Never use it.")

    if re.search(r"(.)\1{2,}", pwd):
        score = max(0, score - 10)
        tips.append("Avoid repeating the same character 3+ times.")

    if re.search(r"(012|123|234|345|456|567|678|789|abc|qwerty)", pwd.lower()):
        score = max(0, score - 10)
        tips.append("Avoid sequential patterns like '123' or 'qwerty'.")

    score = max(0, min(100, score))

    if score >= 80:
        rating = "Strong"
    elif score >= 60:
        rating = "Good"
    elif score >= 40:
        rating = "Fair"
    else:
        rating = "Weak"

    return {
        "length": length,
        "score": score,
        "rating": rating,
        "entropy_bits": entropy,
        "checks": {
            "length_12": length >= 12,
            "lower": has_lower,
            "upper": has_upper,
            "digit": has_digit,
            "special": has_special,
        },
        "tips": tips if tips else ["Great password! Store it in a password manager and enable MFA."],
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.get_json(silent=True) or {}
    pwd = data.get("password", "")
    if not pwd:
        return jsonify({"error": "Password cannot be empty."}), 400

    result = analyze_password(pwd)

    # Store ONLY anonymized metadata — NEVER raw passwords
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO checks (checked_at, length, score, rating, entropy_bits) VALUES (?, ?, ?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), result["length"], result["score"], result["rating"], result["entropy_bits"]),
    )
    conn.commit()
    conn.close()

    return jsonify(result)


@app.route("/api/history", methods=["GET"])
def api_history():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, checked_at, length, score, rating, entropy_bits FROM checks ORDER BY id DESC LIMIT 10"
    ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)