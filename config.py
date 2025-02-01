import os
from datetime import timedelta


class Config:
    # Conexión MySQL
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'SQLALCHEMY_DATABASE_URI',
        'mysql+pymysql://root:@localhost/biinappDB'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Seguridad
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default-secret-key')
    JWT_SECRET_KEY = os.environ.get(
        'JWT_SECRET_KEY', 'super-seguro-biinapp')  # Clave para JWT

    # Configuración de expiración del token auth
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)  # Token válido por 12 horas
