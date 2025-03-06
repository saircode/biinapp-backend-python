from flask import jsonify
from app.models.portfolio_property import PortfolioProperty
from app.models.user import User
from app import db
from app.Helpers.slug_helper import generate_slug


def get_portfolio_properties(user_id):
    """Retrieve all portfolio properties for a given user."""
    properties = PortfolioProperty.query.filter_by(user_id=user_id) \
        .order_by(PortfolioProperty.id.desc()).all()

    properties_data = [{
        "id": prop.id,
        "name": prop.name,
        "rental_value": prop.rental_value,  # Asegúrate de que este campo existe en el modelo
        "user_id": prop.user_id
    } for prop in properties]

    return jsonify({
        "message": "Properties of portfolio retrieved successfully",
        "data": properties_data
    }), 200


def get_portfolio_property(property_id, user_id):
    """Retrieve a specific portfolio property by ID."""
    property = PortfolioProperty.query.filter_by(
        id=property_id, user_id=user_id).first()

    if not property:
        return jsonify({"message": "Portfolio property not found"}), 404

    property_data = {
        "id": property.id,
        "name": property.name,
        "value": property.value,
        "user_id": property.user_id
    }

    return jsonify({
        "message": "Portfolio property retrieved successfully",
        "data": property_data
    }), 200


def store_portfolio_property(data):
    """Create a new portfolio property."""
    user_id = data.get('user_id')
    name = data.get('name')

    if not user_id or not name:
        return jsonify({"message": "User ID and name are required"}), 400

    # Validate if user exists
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"message": "User not found"}), 404

    # Generate a unique slug
    slug = generate_slug(name)

    new_property = PortfolioProperty(
        user_id=user_id,
        name=name,
        slug=slug,
        rental_value=data.get('rental_value'),
        built_area=data.get('built_area'),
        address=data.get('address'),
        latitude=data.get('latitude'),
        longitude=data.get('longitude'),
        status=data.get('status')
    )

    # Save to database
    db.session.add(new_property)
    db.session.commit()

    property_data = {
        "id": new_property.id,
        "name": new_property.name,
        "slug": new_property.slug,
        "rental_value": new_property.rental_value,
        "built_area": new_property.built_area,
        "address": new_property.address,
        "latitude": new_property.latitude,
        "longitude": new_property.longitude,
        "status": new_property.status
    }

    return jsonify({
        "message": "Portfolio property created successfully",
        "data": property_data
    }), 201
