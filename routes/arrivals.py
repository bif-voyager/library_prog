from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, BookArrival, Book, Employee

arrivals_bp = Blueprint('arrivals', __name__)


@arrivals_bp.route('/')
def list():
    """Список поступлений книг."""
    arrivals = BookArrival.query.order_by(BookArrival.id.desc()).all()
    return render_template('arrivals/list.html', arrivals=arrivals)


@arrivals_bp.route('/add', methods=['GET', 'POST'])
def add():
    """Добавление записи о поступлении."""
    if request.method == 'POST':
        arrival = BookArrival(
            book_id=int(request.form['book_id']),
            employee_id=int(request.form['employee_id']),
            title=request.form['title'],
            author=request.form.get('author', ''),
            year_published=int(request.form['year_published']) if request.form.get('year_published') else None,
            genre=request.form.get('genre', ''),
            arrival_date=date.fromisoformat(request.form['arrival_date']),
            quantity=int(request.form['quantity']),
            arrival_reason=request.form.get('arrival_reason', '')
        )
        db.session.add(arrival)
        db.session.commit()
        flash('Запись о поступлении добавлена', 'success')
        return redirect(url_for('arrivals.list'))

    books = Book.query.order_by(Book.title).all()
    employees = Employee.query.order_by(Employee.full_name).all()
    return render_template('arrivals/form.html', arrival=None,
                           books=books, employees=employees)


@arrivals_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование записи о поступлении."""
    arrival = BookArrival.query.get_or_404(id)
    if request.method == 'POST':
        arrival.book_id = int(request.form['book_id'])
        arrival.employee_id = int(request.form['employee_id'])
        arrival.title = request.form['title']
        arrival.author = request.form.get('author', '')
        arrival.year_published = int(request.form['year_published']) if request.form.get('year_published') else None
        arrival.genre = request.form.get('genre', '')
        arrival.arrival_date = date.fromisoformat(request.form['arrival_date'])
        arrival.quantity = int(request.form['quantity'])
        arrival.arrival_reason = request.form.get('arrival_reason', '')
        db.session.commit()
        flash('Запись обновлена', 'success')
        return redirect(url_for('arrivals.list'))

    books = Book.query.order_by(Book.title).all()
    employees = Employee.query.order_by(Employee.full_name).all()
    return render_template('arrivals/form.html', arrival=arrival,
                           books=books, employees=employees)


@arrivals_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление записи о поступлении."""
    arrival = BookArrival.query.get_or_404(id)
    db.session.delete(arrival)
    db.session.commit()
    flash('Запись о поступлении удалена', 'success')
    return redirect(url_for('arrivals.list'))
