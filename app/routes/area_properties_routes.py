from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import request, jsonify
from flask import Blueprint, request
from app.controllers.area_properties_controller import register_property_study, update_property_study, delete_property_study
from flask_jwt_extended import jwt_required

area_property = Blueprint('area_study_properties', __name__, url_prefix='/v1')

@area_property.route('/area-study/<int:area_id>/properties', methods=['POST'])
@jwt_required()  # Esto asegura que el endpoint requiere un token JWT válido
def can_register(area_id):
    try:
        # Obtener los datos enviados en la solicitud
        data = request.json

        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Agregar el user_id y el area_id a los datos
        data['user_id'] = user_id
        data['area_id'] = area_id

        # Llamar a la función que procesa los datos
        return register_property_study(data)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400

@area_property.route('/area-study/<int:area_id>/properties/<int:property_id>', methods=['PUT'])
@jwt_required()  # Esto asegura que el endpoint requiere un token JWT válido
def update_property(area_id, property_id):
    try:
        # Obtener los datos enviados en la solicitud
        data = request.json

        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Agregar el user_id, area_id y property_id a los datos
        data['user_id'] = user_id
        data['area_id'] = area_id
        data['property_id'] = property_id

        # Llamar a la función que procesa los datos para actualizar
        return update_property_study(data)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400


@area_property.route('/area-study/<int:area_id>/properties/<int:property_id>', methods=['DELETE'])
@jwt_required()  # Esto asegura que el endpoint requiere un token JWT válido
def delete_property(area_id, property_id):
    try:
        # Obtener los datos enviados en la solicitud
        data = request.json

        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Agregar el user_id, area_id y property_id a los datos
        data['user_id'] = user_id
        data['area_id'] = area_id
        data['property_id'] = property_id

        # Llamar a la función que procesa los datos para actualizar
        return delete_property_study(data)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400
