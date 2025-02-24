from flask import Blueprint, request, jsonify
from app.controllers.user_controller import register_user, login_user, update_token
from flask_jwt_extended import jwt_required, get_jwt_identity

user_bp = Blueprint('user', __name__, url_prefix='/v1')


@user_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    return register_user(data)


@user_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    return login_user(data)


@user_bp.route('/refresh-token', methods=['POST'])
@jwt_required()  # Esto asegura que el endpoint requiere un token JWT válido
def can_update_token():
    try:
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Llamar a la función que procesa los datos
        return update_token(user_id)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400
