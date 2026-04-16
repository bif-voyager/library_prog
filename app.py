from datetime import datetime
from flask import Flask
from config import Config
from models import db


def create_app():
    """Создание и настройка Flask-приложения."""
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    # Регистрация маршрутов
    from routes.main import main_bp
    from routes.books import books_bp
    from routes.readers import readers_bp
    from routes.employees import employees_bp
    from routes.issues import issues_bp
    from routes.arrivals import arrivals_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(books_bp, url_prefix='/books')
    app.register_blueprint(readers_bp, url_prefix='/readers')
    app.register_blueprint(employees_bp, url_prefix='/employees')
    app.register_blueprint(issues_bp, url_prefix='/issues')
    app.register_blueprint(arrivals_bp, url_prefix='/arrivals')

    # Контекстный процессор для доступа к текущему году в шаблонах
    @app.context_processor
    def inject_now():
        return {'now': datetime.now()}

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
