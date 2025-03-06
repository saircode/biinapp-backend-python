from flask_cors import CORS  # Importa CORS
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from config import Config

# Inicializar extensiones
db = SQLAlchemy()
jwt = JWTManager()


def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    app.config.from_object(Config)

    # Inicializar extensiones
    db.init_app(app)
    jwt.init_app(app)

    # Configurar CORS para permitir peticiones desde localhost (desarrollo) y biinapp.com (producción)
    CORS(app, resources={
         r"/*": {"origins": ["http://localhost:5173", "https://biinapp.com"]}})

    # Registrar rutas
    from .routes.user_routes import user_bp
    app.register_blueprint(user_bp)
    from .routes.area_study_routes import area_study
    app.register_blueprint(area_study)
    from .routes.area_properties_routes import area_property
    app.register_blueprint(area_property)
    from .routes.portfolio_properties_routes import portfolio_properties
    app.register_blueprint(portfolio_properties)

    # Importar modelos explícitamente para que Flask-Migrate los detecte
    from app.models.user import User
    from app.models.area_of_study import AreaStudy
    from app.models.area_property import AreaProperty
    from app.models.portfolio_property import PortfolioProperty

    return app
