# app.py

from flask import Flask, request, jsonify, render_template
from datetime import datetime
import sqlite3
from chatbot import smart_chatbot
from scraper import scrape_website

app = Flask(__name__)

# -------------------------------
# Database setup
# -------------------------------
def init_db():
    with sqlite3.connect("scraped_data.db") as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS scraped_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            selector TEXT,
            content TEXT,
            date_scraped TEXT
        )
        """)
init_db()

# -------------------------------
# Home Page Route
# -------------------------------
@app.route('/')
def home():
    return render_template("index.html")

# -------------------------------
# Web Scraping Route
# -------------------------------
@app.route('/scrape', methods=['POST'])
def scrape():
    data = request.get_json()
    url = data.get("url")
    selector = data.get("selector")

    if not url or not selector:
        return jsonify({"error": "⚠️ Please provide both URL and selector."}), 400

    scraped_data = scrape_website(url, selector)
    date_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with sqlite3.connect("scraped_data.db") as conn:
        conn.execute(
            "INSERT INTO scraped_data (url, selector, content, date_scraped) VALUES (?, ?, ?, ?)",
            (url, selector, str(scraped_data), date_now)
        )

    return jsonify({
        "message": "✅ Scraping successful!",
        "url": url,
        "selector_used": selector,
        "data": scraped_data
    })

# -------------------------------
# Chatbot Route
# -------------------------------
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    bot_reply = smart_chatbot(user_message)
    formatted_reply = f"You: {user_message}\nBot: {bot_reply}"
    return jsonify({"reply": formatted_reply})

# -------------------------------
# Run Flask App
# -------------------------------
if __name__ == '__main__':
    app.run(debug=True)
