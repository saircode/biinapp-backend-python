from flask import jsonify
from app.models.user import User
from app import db
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash


def register_user(data):
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not name or not email or not password:
        return jsonify({"message": "Name, email, and password are required"}), 400

    # Normalizar el correo (opcional, pero recomendado)
    email = email.strip().lower()

    # Verificar si el usuario ya está registrado
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        # Código HTTP 409: Conflicto
        return jsonify({"message": "Email is already registered"}), 409

    # Encriptar la contraseña
    hashed_password = generate_password_hash(password, method="pbkdf2:sha256")

    # Crear usuario
    new_user = User(name=name, email=email, password=hashed_password)
    db.session.add(new_user)
    db.session.commit()

    # Generar token de acceso
    access_token = create_access_token(identity=str(new_user.id))

    auth_info = {
        "name": new_user.name,
        "email": new_user.email,
        "token": access_token
    }

    return jsonify(auth_info=auth_info), 201


def login_user(data):
    email = data.get('email')
    password = data.get('password')

    user = User.query.filter_by(email=email).first()

    if not user or not check_password_hash(user.password, password):
        return jsonify({"message": "Invalid email or password"}), 401

    # Convertir user.id a string para evitar problemas con JWT
    access_token = create_access_token(identity=str(user.id))
    auth_info = {
        "name": user.name,
        "email": user.email,
        "token": access_token
    }
    return jsonify(auth_info=auth_info), 200


def update_token(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"message": "User not found"}), 404

    # Generar nuevo token sin pedir contraseña
    access_token = create_access_token(identity=str(user.id))

    auth_info = {
        "name": user.name,
        "email": user.email,
        "token": access_token
    }
    return jsonify(auth_info=auth_info), 200
