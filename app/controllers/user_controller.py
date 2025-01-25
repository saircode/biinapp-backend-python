from flask import jsonify
from app.models.user import User
from app import db
from flask_jwt_extended import create_access_token


def register_user(data):
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not name or not email or not password:
        return jsonify({"message": "name, email, and password are required"}), 400

    # Verificar si el usuario ya existe
    if User.query.filter_by(email=email).first():
        return jsonify({"message": "Email already exists"}), 400

    # Crear usuario
    new_user = User(name=name, email=email, password=password)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"}), 201


def login_user(data):
    email = data.get('email')
    password = data.get('password')

    user = User.query.filter_by(email=email).first()

    if not user or user.password != password:
        return jsonify({"message": "Invalid email or password"}), 401

    # Convertir user.id a string
    access_token = create_access_token(identity=str(user.id))
    return jsonify(access_token=access_token), 200



