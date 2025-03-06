from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import request, jsonify
from flask import Blueprint, request
from app.controllers.portfolio_properties_controller import get_portfolio_properties, get_portfolio_property, store_portfolio_property
from flask_jwt_extended import jwt_required

portfolio_properties = Blueprint(
    'portfolio_properties', __name__, url_prefix='/v1')


@portfolio_properties.route('/portfolio', methods=['GET'])
@jwt_required()
def get_data():
    try:
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Llamar a la función que procesa los datos
        area_study_id = request.args.get('id')  # Get the "id" query parameter

        if area_study_id:  # If 'id' is provided, fetch specific area study
            return get_portfolio_property(area_study_id, user_id)
        else:  # Otherwise, fetch all area studies
            return get_portfolio_properties(user_id)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400


@portfolio_properties.route('/portfolio', methods=['POST'])
@jwt_required()
def can_register():
    try:
        # Obtener los datos enviados en la solicitud
        data = request.json
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()
        data['user_id'] = user_id
        # Llamar a la función que procesa los datos
        return store_portfolio_property(data)

    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400
