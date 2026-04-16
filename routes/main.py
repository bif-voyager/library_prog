from flask import Blueprint, render_template
from models import db, Book, Reader, Employee, IssueLog, BookArrival

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """Главная страница с карточками статистики."""
    stats = {
        'books': Book.query.count(),
        'readers': Reader.query.count(),
        'employees': Employee.query.count(),
        'issues': IssueLog.query.count(),
        'arrivals': BookArrival.query.count()
    }
    recent_issues = (
        IssueLog.query
        .order_by(IssueLog.id.desc())
        .limit(5)
        .all()
    )
    return render_template('index.html', stats=stats, recent_issues=recent_issues)
