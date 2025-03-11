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
        "slug": prop.slug,
        "name": prop.name,
        # Asegúrate de que este campo existe en el modelo
        "rental_value": prop.rental_value,
        "address": prop.address,
        "latitude": prop.latitude,
        "longitude": prop.longitude,
        "status": prop.status,
        "built_area": prop.built_area

    } for prop in properties]

    return jsonify({
        "message": "Properties of portfolio retrieved successfully",
        "data": properties_data
    }), 200


def get_portfolio_property(slug, user_id):
    """Retrieve a specific portfolio property by slug."""
    property = PortfolioProperty.query.filter_by(
        slug=slug, user_id=user_id).first()

    if not property:
        return jsonify({"message": "Portfolio property not found"}), 404

    property_data = {
        "slug": property.slug,
        "name": property.name,
        "rental_value": property.rental_value,
        "address": property.address,
        "latitude": property.latitude,
        "longitude": property.longitude,
        "status": property.status,
        "built_area": property.built_area
    }

    return jsonify({
        "message": "Portfolio property retrieved successfully",
        "data": property_data
    }), 200


def generate_unique_slug(user_id, name):
    """Generate a unique slug for the portfolio property."""
    base_slug = generate_slug(name)
    existing_count = (
        PortfolioProperty.query
        .filter(PortfolioProperty.user_id == user_id, PortfolioProperty.slug.like(f"{base_slug}%"))
        .count()
    )

    # Si existen registros previos, agregar un consecutivo
    return f"{base_slug}-{existing_count + 1}" if existing_count else base_slug


def store_portfolio_property(data):
    """Create a new portfolio property with a unique slug per user."""
    user_id = data.get('user_id')
    name = data.get('name')

    if not user_id or not name:
        return jsonify({"message": "User ID and name are required"}), 400

    # Validate if user exists
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"message": "User not found"}), 404

    # Generate a unique slug for this user
    slug = generate_unique_slug(user_id, name)

    location = data.get('location', {})
    address = location.get('address')
    latitude = location.get('latitude')
    longitude = location.get('longitude')

    new_property = PortfolioProperty(
        user_id=user_id,
        name=name,
        slug=slug,
        rental_value=data.get('rental_value'),
        built_area=data.get('built_area'),
        address=address,
        latitude=latitude,
        longitude=longitude,
        status=data.get('status')
    )

    # Save to database
    db.session.add(new_property)
    db.session.commit()

    return jsonify({
        "message": "Portfolio property created successfully",
        "data": {
            "name": new_property.name,
            "slug": new_property.slug,
            "rental_value": new_property.rental_value,
            "built_area": new_property.built_area,
            "address": new_property.address,
            "latitude": new_property.latitude,
            "longitude": new_property.longitude,
            "status": new_property.status
        }
    }), 201


def update_portfolio_property(data):
    """Update an existing portfolio property by slug."""
    slug = data.get('slug')
    user_id = data.get('user_id')

    if not slug or not user_id:
        return jsonify({"message": "Slug and user ID are required"}), 400

    property = PortfolioProperty.query.filter_by(
        slug=slug, user_id=user_id).first()

    if not property:
        return jsonify({"message": "Portfolio property not found"}), 404

    new_name = data.get('name')
    if new_name and new_name != property.name:
        property.slug = generate_unique_slug(user_id, new_name)
        property.name = new_name

    property.rental_value = data.get('rental_value', property.rental_value)
    property.built_area = data.get('built_area', property.built_area)

    location = data.get('location', {})
    property.address = location.get('address', property.address)
    property.latitude = location.get('latitude', property.latitude)
    property.longitude = location.get('longitude', property.longitude)

    property.status = data.get('status', property.status)

    db.session.commit()

    return jsonify({
        "message": "Portfolio property updated successfully",
        "data": {
            "name": property.name,
            "slug": property.slug,
            "rental_value": property.rental_value,
            "built_area": property.built_area,
            "address": property.address,
            "latitude": property.latitude,
            "longitude": property.longitude,
            "status": property.status
        }
    }), 200


def delete_portfolio_property(slug, user_id):
    """Delete an existing portfolio property by slug."""
    property = PortfolioProperty.query.filter_by(
        slug=slug, user_id=user_id).first()

    if not property:
        return jsonify({"message": "Portfolio property not found"}), 404

    db.session.delete(property)
    db.session.commit()

    return jsonify({"message": "Portfolio property deleted successfully"}), 200
