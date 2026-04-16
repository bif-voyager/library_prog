from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from models import db, Book

books_bp = Blueprint('books', __name__)


@books_bp.route('/')
def list():
    """Список книг с поиском по названию и автору."""
    search = request.args.get('search', '').strip()
    if search:
        books = Book.query.filter(
            db.or_(
                Book.title.ilike(f'%{search}%'),
                Book.author.ilike(f'%{search}%')
            )
        ).order_by(Book.id).all()
    else:
        books = Book.query.order_by(Book.id).all()
    return render_template('books/list.html', books=books, search=search)


@books_bp.route('/add', methods=['GET', 'POST'])
def add():
    """Добавление новой книги."""
    if request.method == 'POST':
        book = Book(
            title=request.form['title'],
            author=request.form['author'],
            year_published=int(request.form['year_published']),
            quantity=int(request.form['quantity']),
            genre=request.form['genre']
        )
        db.session.add(book)
        db.session.commit()
        flash('Книга успешно добавлена', 'success')
        return redirect(url_for('books.list'))
    return render_template('books/form.html', book=None)


@books_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование книги."""
    book = Book.query.get_or_404(id)
    if request.method == 'POST':
        book.title = request.form['title']
        book.author = request.form['author']
        book.year_published = int(request.form['year_published'])
        book.quantity = int(request.form['quantity'])
        book.genre = request.form['genre']
        db.session.commit()
        flash('Книга успешно обновлена', 'success')
        return redirect(url_for('books.list'))
    return render_template('books/form.html', book=book)


@books_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление книги."""
    book = Book.query.get_or_404(id)
    try:
        db.session.delete(book)
        db.session.commit()
        flash('Книга удалена', 'success')
    except IntegrityError:
        db.session.rollback()
        flash('Невозможно удалить книгу: есть связанные записи в журнале выдачи или поступлениях', 'danger')
    return redirect(url_for('books.list'))
