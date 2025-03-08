from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import request, jsonify
from flask import Blueprint, request
from app.controllers.portfolio_properties_controller import get_portfolio_properties, get_portfolio_property, store_portfolio_property, update_portfolio_property, delete_portfolio_property
from flask_jwt_extended import jwt_required

portfolio_properties = Blueprint(
    'portfolio_properties', __name__, url_prefix='/v1')


@portfolio_properties.route('/portfolio-properties/', defaults={'slug_property': None}, methods=['GET'])
@portfolio_properties.route('/portfolio-properties/<string:slug_property>/', methods=['GET'])
@jwt_required()
def get_data(slug_property):
    try:
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        if slug_property:  # If 'slug_property' is provided, fetch specific portfolio property
            return get_portfolio_property(slug_property, user_id)
        else:  # Otherwise, fetch all portfolio properties
            return get_portfolio_properties(user_id)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400


@portfolio_properties.route('/portfolio-properties', methods=['POST'])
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


@portfolio_properties.route('/portfolio-properties/<string:slug_property>/', methods=['PUT'])
@jwt_required()
def update_property(slug_property):
    try:
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Obtener los datos enviados en la solicitud
        data = request.json
        data['user_id'] = user_id
        data['slug'] = slug_property

        # return jsonify(data)

        # Llamar a la función que procesa los datos
        return update_portfolio_property(data)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400


@portfolio_properties.route('/portfolio-properties/<string:slug_property>/', methods=['DELETE'])
@jwt_required()
def delete_property(slug_property):
    try:
        # Extraer la identidad del usuario desde el token
        user_id = get_jwt_identity()

        # Llamar a la función que procesa los datos
        return delete_portfolio_property(slug_property, user_id)
    except Exception as e:
        # Manejar errores de forma adecuada
        return jsonify({'error': str(e)}), 400
