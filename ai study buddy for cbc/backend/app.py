import os
from flask import Flask, jsonify, request, session
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import pymysql
import requests as req

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "supersecretkey")
CORS(app, supports_credentials=True)

# ------------------------
# Database connection
# ------------------------
def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",          # change to your MySQL user
        password="",          # change to your MySQL password
        database="ai_study_buddy",
        cursorclass=pymysql.cursors.DictCursor
    )

# ------------------------
# Auth Endpoints
# ------------------------
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username, email, password = data.get("username"), data.get("email"), data.get("password")
    if not username or not email or not password:
        return jsonify({"error": "All fields required"}), 400

    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM users WHERE username=%s OR email=%s", (username, email))
        if cur.fetchone():
            return jsonify({"error": "Username or Email already exists"}), 400

        hashed = generate_password_hash(password)
        cur.execute("INSERT INTO users (username, email, password_hash) VALUES (%s,%s,%s)", 
                    (username, email, hashed))
    conn.commit()
    conn.close()
    return jsonify({"message": "User registered successfully"}), 201


@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username, password = data.get("username"), data.get("password")
    if not username or not password:
        return jsonify({"error": "Missing fields"}), 400

    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cur.fetchone()
    conn.close()

    if not user or not check_password_hash(user["password_hash"], password):
        return jsonify({"error": "Invalid credentials"}), 401

    session["user_id"] = user["id"]
    session["username"] = user["username"]
    session["role"] = user["role"]

    return jsonify({"message": "Login successful", "user": {"id": user["id"], "username": user["username"], "role": user["role"]}})


@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({"message": "Logged out"})


# ------------------------
# Flashcards Endpoints
# ------------------------
@app.route('/api/flashcards', methods=['GET'])
def get_flashcards():
    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM flashcards ORDER BY created_at DESC")
        rows = cur.fetchall()
    conn.close()
    return jsonify(rows)


@app.route('/api/flashcards', methods=['POST'])
def add_flashcard():
    data = request.json
    title, front, back = data.get("title"), data.get("front"), data.get("back")
    if not title or not front or not back:
        return jsonify({"error": "All fields required"}), 400

    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute("INSERT INTO flashcards (title, front, back) VALUES (%s, %s, %s)", (title, front, back))
    conn.commit()
    conn.close()
    return jsonify({"message": "Flashcard added"}), 201


# ------------------------
# AI Ask Endpoint (Hugging Face API)
# ------------------------
HUGGINGFACE_API = "https://api-inference.huggingface.co/models/deepset/roberta-base-squad2"
HF_TOKEN = os.getenv("HF_TOKEN", "your_hf_api_token_here")  # ⚠️ Add your Hugging Face API key here

@app.route('/api/ask', methods=['POST'])
def ask_ai():
    data = request.json
    question = data.get("question")
    if not question:
        return jsonify({"error": "Question required"}), 400

    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": {"question": question, "context": "This is an AI study buddy for CBC learning."}}

    try:
        r = req.post(HUGGINGFACE_API, headers=headers, json=payload, timeout=10)
        r.raise_for_status()
        return jsonify({"result": r.json()})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
