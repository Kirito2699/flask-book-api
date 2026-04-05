from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()

books = [
    {"id": 1, "title": "Python Basics", "author": "John"},
    {"id": 2, "title": "Flask Guide", "author": "Alice"}
]

@app.route('/')
def home():
    return "Welcome to my Flask API!"

@app.route('/books', methods=['GET'])
def get_books():
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()

    conn.close()

    books = []
    for row in rows:
        books.append({
            "id": row[0],
            "title": row[1],
            "author": row[2]
        })

    return jsonify(books)

# 🔥 NEW: POST API
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()

    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books (title, author) VALUES (?, ?)",
        (data["title"], data["author"])
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Book added successfully"}), 201

@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    data = request.get_json()

    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE books SET title = ?, author = ? WHERE id = ?",
        (data.get("title"), data.get("author"), id)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Book updated successfully"})

@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM books WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return jsonify({"message": "Book deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)