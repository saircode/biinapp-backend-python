from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import request, jsonify
from flask import Blueprint, request
from app.controllers.area_study_controller import register_area_study, get_area_study, get_all_area_study, update_area_study, delete_area_study
from flask_jwt_extended import jwt_required

area_study = Blueprint('area_study', __name__, url_prefix='/v1')


@area_study.route('/area-study', methods=['POST'])
@jwt_required()  # Esto asegura que el endpoint requiere un token JWT válido
def can_register():
    try:
        # Obtener los datos enviados en la solicitud
        data = request.json

        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Puedes agregar el user_id a los datos o usarlo directamente
        data['user_id'] = user_id

        # Llamar a la función que procesa los datos
        return register_area_study(data)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400


@area_study.route('/area-study', methods=['GET'])
@jwt_required()
def get_data():
    try:
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Llamar a la función que procesa los datos
        area_study_id = request.args.get('id')  # Get the "id" query parameter

        if area_study_id:  # If 'id' is provided, fetch specific area study
            return get_area_study(area_study_id, user_id)
        else:  # Otherwise, fetch all area studies
            return get_all_area_study(user_id)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400


@area_study.route('/area-study', methods=['PUT'])
@jwt_required()  # Esto asegura que el endpoint requiere un token JWT válido
def can_update():
    try:
        # Obtener los datos enviados en la solicitud
        data = request.json

        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Puedes agregar el user_id a los datos o usarlo directamente
        data['user_id'] = user_id

        # Llamar a la función que procesa los datos
        return update_area_study(data)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400


@area_study.route('/area-study', methods=['DELETE'])
@jwt_required()  # Esto asegura que el endpoint requiere un token JWT válido
def can_delete():
    try:
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Obtener el ID del área de estudio a eliminar
        area_id = request.args.get('id')

        # Llamar a la función que procesa los datos
        return delete_area_study(area_id, user_id)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400
