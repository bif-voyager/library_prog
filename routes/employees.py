from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from models import db, Employee

employees_bp = Blueprint('employees', __name__)


@employees_bp.route('/')
def list():
    """Список сотрудников."""
    employees = Employee.query.order_by(Employee.id).all()
    return render_template('employees/list.html', employees=employees)


@employees_bp.route('/add', methods=['GET', 'POST'])
def add():
    """Добавление нового сотрудника."""
    if request.method == 'POST':
        employee = Employee(
            full_name=request.form['full_name'],
            position=request.form['position']
        )
        db.session.add(employee)
        db.session.commit()
        flash('Сотрудник успешно добавлен', 'success')
        return redirect(url_for('employees.list'))
    return render_template('employees/form.html', employee=None)


@employees_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование сотрудника."""
    employee = Employee.query.get_or_404(id)
    if request.method == 'POST':
        employee.full_name = request.form['full_name']
        employee.position = request.form['position']
        db.session.commit()
        flash('Данные сотрудника обновлены', 'success')
        return redirect(url_for('employees.list'))
    return render_template('employees/form.html', employee=employee)


@employees_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление сотрудника."""
    employee = Employee.query.get_or_404(id)
    try:
        db.session.delete(employee)
        db.session.commit()
        flash('Сотрудник удалён', 'success')
    except IntegrityError:
        db.session.rollback()
        flash('Невозможно удалить сотрудника: есть связанные записи', 'danger')
    return redirect(url_for('employees.list'))
