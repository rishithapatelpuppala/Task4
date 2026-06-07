from flask import Flask, render_template, jsonify
import sqlite3
import requests

app = Flask(__name__)

# Initialize Database
def init_db():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_quote")
def get_quote():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=10
        )

        data = response.json()

        quote = data["quote"]
        author = data["author"]

        conn = sqlite3.connect("quotes.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO quotes (quote, author) VALUES (?, ?)",
            (quote, author)
        )

        conn.commit()
        conn.close()

        return jsonify({
            "success": True,
            "quote": quote,
            "author": author
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })


@app.route("/history")
def history():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT quote, author
        FROM quotes
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    quotes = []

    for row in rows:
        quotes.append({
            "quote": row[0],
            "author": row[1]
        })

    return jsonify(quotes)


@app.route("/clear_history")
def clear_history():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM quotes")

    conn.commit()
    conn.close()

    return jsonify({"message": "History Cleared"})


if __name__ == "__main__":
    app.run(debug=True)