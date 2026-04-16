from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Book(db.Model):
    """Книга."""
    __tablename__ = 'books'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)           # Название
    author = db.Column(db.String(150), nullable=False)          # Автор
    year_published = db.Column(db.Integer, nullable=False)      # Год_издания
    quantity = db.Column(db.Integer, nullable=False, default=0) # Количество
    genre = db.Column(db.String(100), nullable=False)           # Жанр

    issues = db.relationship('IssueLog', backref='book', lazy=True)
    arrivals = db.relationship('BookArrival', backref='book', lazy=True)

    def __repr__(self):
        return f'<Book {self.title}>'


class Employee(db.Model):
    """Сотрудник."""
    __tablename__ = 'employees'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)  # ФИО
    position = db.Column(db.String(100), nullable=False)   # Должность

    issues = db.relationship('IssueLog', backref='employee', lazy=True)
    arrivals = db.relationship('BookArrival', backref='employee', lazy=True)

    def __repr__(self):
        return f'<Employee {self.full_name}>'


class Reader(db.Model):
    """Читатель."""
    __tablename__ = 'readers'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)     # ФИО
    address = db.Column(db.String(255))                       # Адрес
    phone = db.Column(db.String(20), nullable=False)          # Телефон
    library_card = db.Column(db.String(150), nullable=False)  # Читательский_билет

    issues = db.relationship('IssueLog', backref='reader', lazy=True)

    def __repr__(self):
        return f'<Reader {self.full_name}>'


class IssueLog(db.Model):
    """Журнал выдачи."""
    __tablename__ = 'issue_log'

    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id'), nullable=False)         # Книга
    reader_id = db.Column(db.Integer, db.ForeignKey('readers.id'), nullable=False)     # Читатель
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id'), nullable=False) # Сотрудник
    phone = db.Column(db.String(20))                                                   # Телефон
    address = db.Column(db.String(255))                                                # Адрес
    book_count = db.Column(db.Integer, default=1)                                      # Кол_во_книг
    issue_date = db.Column(db.Date, nullable=False)                                    # Дата_выдачи
    return_period = db.Column(db.String(100))                                          # Срок_выдачи
    actual_return_date = db.Column(db.Date, nullable=True)                             # Фактическая_дата_возврата

    def __repr__(self):
        return f'<IssueLog {self.id}>'


class BookArrival(db.Model):
    """Поступление книг."""
    __tablename__ = 'book_arrivals'

    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id'), nullable=False)         # Книга
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id'), nullable=False) # Сотрудник
    title = db.Column(db.String(255), nullable=False)                                  # Название
    author = db.Column(db.String(150))                                                 # Автор
    year_published = db.Column(db.Integer)                                             # Год_издания
    genre = db.Column(db.String(100))                                                  # Жанр
    arrival_date = db.Column(db.Date, nullable=False)                                  # Дата
    quantity = db.Column(db.Integer, nullable=False, default=0)                        # Количество
    arrival_reason = db.Column(db.String(255))                                         # Причина_поступления

    def __repr__(self):
        return f'<BookArrival {self.id}>'
