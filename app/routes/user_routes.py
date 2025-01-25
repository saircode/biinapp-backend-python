from flask import Blueprint, request
from app.controllers.user_controller import register_user, login_user
from flask_jwt_extended import jwt_required

user_bp = Blueprint('user', __name__, url_prefix='/v1')


@user_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    return register_user(data)


@user_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    return login_user(data)


@user_bp.route('/example-protected', methods=['GET'])
@jwt_required()
def protected():
    return {"message": "You have access to this protected route!"}, 200
