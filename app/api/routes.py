from flask import jsonify, request
from app.api import api_bp
from app.models import db, Book

@api_bp.route('/books', methods=['GET'])
def get_books():
    books = Book.query.all()
    return jsonify([book.to_dict() for book in books]), 200

@api_bp.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': 'Book not found'}), 404
    return jsonify(book.to_dict()), 200

@api_bp.route('/books', methods=['POST'])
def create_book_api():
    data = request.get_json() or {}
    if 'title' not in data or 'author' not in data:
        return jsonify({'error': 'Title and Author are required'}), 400

    new_book = Book(
        title=data.get('title'),
        author=data.get('author'),
        genre=data.get('genre', 'General'),
        status=data.get('status', 'Want to Read'),
        rating=data.get('rating')
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify(new_book.to_dict()), 201

@api_bp.route('/books/<int:book_id>', methods=['PUT'])
def update_book_api(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': 'Book not found'}), 404

    data = request.get_json() or {}
    book.title = data.get('title', book.title)
    book.author = data.get('author', book.author)
    book.genre = data.get('genre', book.genre)
    book.status = data.get('status', book.status)
    book.rating = data.get('rating', book.rating)

    db.session.commit()
    return jsonify(book.to_dict()), 200

@api_bp.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book_api(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': 'Book not found'}), 404

    db.session.delete(book)
    db.session.commit()
    return jsonify({'message': 'Book deleted successfully'}), 200