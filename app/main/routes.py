from flask import render_template, request, redirect, url_for, flash, session
from app.main import main_bp
from app.models import db, Book

@main_bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST' and 'status_filter' in request.form:
        session['status_filter'] = request.form.get('status_filter')
        return redirect(url_for('main.index'))

    current_filter = session.get('status_filter', 'All')

    query = Book.query
    if current_filter != 'All':
        query = query.filter_by(status=current_filter)

    books = query.all()
    return render_template('index.html', books=books, current_filter=current_filter)

@main_bp.route('/create', methods=['GET', 'POST'])
def create_book():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        genre = request.form.get('genre')
        status = request.form.get('status')
        rating = request.form.get('rating')

        if not title or not author:
            flash('Title and Author are required!', 'danger')
            return render_template('create.html')

        new_book = Book(
            title=title,
            author=author,
            genre=genre,
            status=status,
            rating=int(rating) if rating else None
        )
        db.session.add(new_book)
        db.session.commit()

        flash('Book added successfully!', 'success')
        return redirect(url_for('main.index')) 

    return render_template('create.html')

@main_bp.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)

    if request.method == 'POST':
        book.title = request.form.get('title')
        book.author = request.form.get('author')
        book.genre = request.form.get('genre')
        book.status = request.form.get('status')
        rating = request.form.get('rating')
        book.rating = int(rating) if rating else None

        db.session.commit()
        flash('Book updated successfully!', 'success')
        return redirect(url_for('main.index'))  

    return render_template('edit.html', book=book)

@main_bp.route('/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    flash('Book deleted successfully!', 'success')
    return redirect(url_for('main.index')) 