from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, IssueLog, Book, Reader, Employee

issues_bp = Blueprint('issues', __name__)


@issues_bp.route('/')
def list():
    """Список записей журнала выдачи с фильтрацией."""
    query = IssueLog.query

    book_id = request.args.get('book_id', type=int)
    reader_id = request.args.get('reader_id', type=int)

    if book_id:
        query = query.filter(IssueLog.book_id == book_id)
    if reader_id:
        query = query.filter(IssueLog.reader_id == reader_id)

    issues = query.order_by(IssueLog.id.desc()).all()
    books = Book.query.order_by(Book.title).all()
    readers = Reader.query.order_by(Reader.full_name).all()

    return render_template(
        'issues/list.html',
        issues=issues,
        books=books,
        readers=readers,
        selected_book_id=book_id,
        selected_reader_id=reader_id
    )


@issues_bp.route('/add', methods=['GET', 'POST'])
def add():
    """Добавление записи о выдаче книги."""
    if request.method == 'POST':
        actual_return = request.form.get('actual_return_date', '').strip()
        issue = IssueLog(
            book_id=int(request.form['book_id']),
            reader_id=int(request.form['reader_id']),
            employee_id=int(request.form['employee_id']),
            phone=request.form.get('phone', ''),
            address=request.form.get('address', ''),
            book_count=int(request.form.get('book_count', 1)),
            issue_date=date.fromisoformat(request.form['issue_date']),
            return_period=request.form.get('return_period', ''),
            actual_return_date=date.fromisoformat(actual_return) if actual_return else None
        )
        db.session.add(issue)
        db.session.commit()
        flash('Запись о выдаче добавлена', 'success')
        return redirect(url_for('issues.list'))

    books = Book.query.order_by(Book.title).all()
    readers = Reader.query.order_by(Reader.full_name).all()
    employees = Employee.query.order_by(Employee.full_name).all()
    return render_template('issues/form.html', issue=None,
                           books=books, readers=readers, employees=employees)


@issues_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование записи о выдаче."""
    issue = IssueLog.query.get_or_404(id)
    if request.method == 'POST':
        actual_return = request.form.get('actual_return_date', '').strip()
        issue.book_id = int(request.form['book_id'])
        issue.reader_id = int(request.form['reader_id'])
        issue.employee_id = int(request.form['employee_id'])
        issue.phone = request.form.get('phone', '')
        issue.address = request.form.get('address', '')
        issue.book_count = int(request.form.get('book_count', 1))
        issue.issue_date = date.fromisoformat(request.form['issue_date'])
        issue.return_period = request.form.get('return_period', '')
        issue.actual_return_date = date.fromisoformat(actual_return) if actual_return else None
        db.session.commit()
        flash('Запись обновлена', 'success')
        return redirect(url_for('issues.list'))

    books = Book.query.order_by(Book.title).all()
    readers = Reader.query.order_by(Reader.full_name).all()
    employees = Employee.query.order_by(Employee.full_name).all()
    return render_template('issues/form.html', issue=issue,
                           books=books, readers=readers, employees=employees)


@issues_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление записи о выдаче."""
    issue = IssueLog.query.get_or_404(id)
    db.session.delete(issue)
    db.session.commit()
    flash('Запись удалена', 'success')
    return redirect(url_for('issues.list'))


@issues_bp.route('/return/<int:id>', methods=['POST'])
def return_book(id):
    """Отметка о возврате книги (устанавливает фактическую дату возврата)."""
    issue = IssueLog.query.get_or_404(id)
    issue.actual_return_date = date.today()
    db.session.commit()
    flash('Книга отмечена как возвращённая', 'success')
    return redirect(url_for('issues.list'))
