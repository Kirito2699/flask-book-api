from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {"id": 1, "title": "Python Basics", "author": "John"},
    {"id": 2, "title": "Flask Guide", "author": "Alice"}
]

@app.route('/')
def home():
    return "Welcome to my Flask API!"

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# 🔥 NEW: POST API
@app.route('/books', methods=['POST'])
def add_book():
    new_book = request.get_json()

    new_book["id"] = len(books) + 1
    books.append(new_book)

    return jsonify({
        "message": "Book added successfully",
        "book": new_book
    }), 201

@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    updated_data = request.get_json()

    for book in books:
        if book["id"] == id:
            book["title"] = updated_data.get("title", book["title"])
            book["author"] = updated_data.get("author", book["author"])

            return jsonify({
                "message": "Book updated successfully",
                "book": book
            })

    return jsonify({"error": "Book not found"}), 404

@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    for book in books:
        if book["id"] == id:
            books.remove(book)
            return jsonify({"message": "Book deleted successfully"})

    return jsonify({"error": "Book not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)