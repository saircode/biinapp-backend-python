from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

# Inicializar extensiones
db = SQLAlchemy()
jwt = JWTManager()


def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Inicializar extensiones
    db.init_app(app)
    jwt.init_app(app)

    # Registrar rutas
    from .routes.user_routes import user_bp
    app.register_blueprint(user_bp)

    return app
