from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import request, jsonify
from flask import Blueprint, request
from app.controllers.area_properties_controller import register_property_study
from flask_jwt_extended import jwt_required

area_property = Blueprint('area_study_properties', __name__, url_prefix='/v1')


@area_property.route('/area-study/properties', methods=['POST'])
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
        return register_property_study(data)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400
