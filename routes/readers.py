from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from models import db, Reader

readers_bp = Blueprint('readers', __name__)


@readers_bp.route('/')
def list():
    """Список читателей с поиском по ФИО."""
    search = request.args.get('search', '').strip()
    if search:
        readers = Reader.query.filter(
            Reader.full_name.ilike(f'%{search}%')
        ).order_by(Reader.id).all()
    else:
        readers = Reader.query.order_by(Reader.id).all()
    return render_template('readers/list.html', readers=readers, search=search)


@readers_bp.route('/add', methods=['GET', 'POST'])
def add():
    """Добавление нового читателя."""
    if request.method == 'POST':
        reader = Reader(
            full_name=request.form['full_name'],
            address=request.form.get('address', ''),
            phone=request.form['phone'],
            library_card=request.form['library_card']
        )
        db.session.add(reader)
        db.session.commit()
        flash('Читатель успешно добавлен', 'success')
        return redirect(url_for('readers.list'))
    return render_template('readers/form.html', reader=None)


@readers_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование читателя."""
    reader = Reader.query.get_or_404(id)
    if request.method == 'POST':
        reader.full_name = request.form['full_name']
        reader.address = request.form.get('address', '')
        reader.phone = request.form['phone']
        reader.library_card = request.form['library_card']
        db.session.commit()
        flash('Данные читателя обновлены', 'success')
        return redirect(url_for('readers.list'))
    return render_template('readers/form.html', reader=reader)


@readers_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление читателя."""
    reader = Reader.query.get_or_404(id)
    try:
        db.session.delete(reader)
        db.session.commit()
        flash('Читатель удалён', 'success')
    except IntegrityError:
        db.session.rollback()
        flash('Невозможно удалить читателя: есть связанные записи в журнале выдачи', 'danger')
    return redirect(url_for('readers.list'))
