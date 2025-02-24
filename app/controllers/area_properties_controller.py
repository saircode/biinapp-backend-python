from flask import jsonify
from app.models.area_property import AreaProperty
from app.models.user import User
from app.models.area_of_study import AreaStudy
from app import db


def register_property_study(data):
    user_id = data.get('user_id')
    area_id = data.get('area_id')
    name = data.get('name')
    rental_value = data.get('rental_value')
    built_area = data.get('built_area')
    property_to_buy = data.get('property_to_buy')
    address = data.get('location', {}).get('address')
    latitude = data.get('location', {}).get('latitude')
    longitude = data.get('location', {}).get('longitude')
    closing_costs = data.get('closing_costs')
    repair_costs = data.get('repair_costs')
    other_costs = data.get('other_costs')

    # 🔍 Finding user...
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"message": "user not found"}), 422

    areastudy = AreaStudy.query.filter_by(id=area_id).first()
    if not areastudy:
        return jsonify({"message": "area of study not found"}), 422

    if not name:
        return jsonify({"message": "name is required"}), 400

     # 📌 If property_to_buy is set to True, update all other properties in the area
    if property_to_buy is not None:
        if property_to_buy:  # If set to True, update others to False
            AreaProperty.query.filter(
                AreaProperty.area_id == area_id
            ).update({"property_to_buy": False})

    # 🏗️ Creating a new property to area selected
    new_property = AreaProperty(
        user_id=user_id,
        area_id=area_id,
        name=name,
        rental_value=rental_value,
        built_area=built_area,
        property_to_buy=property_to_buy,
        address=address,
        latitude=latitude,
        longitude=longitude,
        closing_costs=closing_costs,
        repair_costs=repair_costs,
        other_costs=other_costs
    )
    db.session.add(new_property)
    db.session.commit()

    # 📦 Building response with the new record data
    new_property_data = {
        "id": new_property.id,  # ✅ Ensuring the model has an id attribute
        "name": new_property.name,
        "rental_value": new_property.rental_value,
        "built_area": new_property.built_area,
        "property_to_buy": new_property.property_to_buy,
        "address": new_property.address,
        "latitude": new_property.latitude,
        "longitude": new_property.longitude
    }

    return jsonify({
        "message": "Property registered successfully",  # 🎉 Success message
        "property": new_property_data
    }), 201


def update_property_study(data):
    property_id = data.get('property_id')
    user_id = data.get('user_id')
    area_id = data.get('area_id')
    name = data.get('name')
    rental_value = data.get('rental_value')
    built_area = data.get('built_area')
    property_to_buy = data.get('property_to_buy')
    address = data.get('location', {}).get('address')
    latitude = data.get('location', {}).get('latitude')
    longitude = data.get('location', {}).get('longitude')
    closing_costs = data.get('closing_costs')
    repair_costs = data.get('repair_costs')
    other_costs = data.get('other_costs')

    # 🔍 Validate if the area of study exists and belongs to the user
    areastudy = AreaStudy.query.filter_by(id=area_id, user_id=user_id).first()
    if not areastudy:
        return jsonify({"message": "Area of study not found or does not belong to the user"}), 422

    # 🔍 Validate if the property exists and belongs to the area of study
    property_to_update = AreaProperty.query.filter_by(
        id=property_id, area_id=area_id).first()
    if not property_to_update:
        return jsonify({"message": "property not found or does not belong to the area of study"}), 422
    property_to_update = AreaProperty.query.filter_by(id=property_id).first()
    if not property_to_update:
        return jsonify({"message": "property not found"}), 404

    # ✅ Updating fields if provided
    if name:
        property_to_update.name = name
    if rental_value:
        property_to_update.rental_value = rental_value
    if built_area:
        property_to_update.built_area = built_area
    if address:
        property_to_update.address = address
    if latitude:
        property_to_update.latitude = latitude
    if longitude:
        property_to_update.longitude = longitude
    if closing_costs:
        property_to_update.closing_costs = closing_costs
    if repair_costs:
        property_to_update.repair_costs = repair_costs
    if other_costs:
        property_to_update.other_costs = other_costs

    # 📌 If property_to_buy is set to True, update all other properties in the area
    if property_to_buy is not None:
        if property_to_buy:  # If set to True, update others to False
            AreaProperty.query.filter(
                AreaProperty.area_id == area_id,
                AreaProperty.id != property_id
            ).update({"property_to_buy": False})

        # Update the current property_to_update
        property_to_update.property_to_buy = property_to_buy

    db.session.commit()

    # 📦 Response with updated data
    updated_property_data = {
        "id": property_to_update.id,
        "name": property_to_update.name,
        "rental_value": property_to_update.rental_value,
        "built_area": property_to_update.built_area,
        "property_to_buy": property_to_update.property_to_buy,
    }

    return jsonify({
        "message": "Property updated successfully",  # 🎉 Success message
        "property": updated_property_data
    }), 200


def delete_property_study(data):
    property_id = data.get('property_id')
    user_id = data.get('user_id')
    area_id = data.get('area_id')

    # 🔍 Validate if the area of study exists and belongs to the user
    areastudy = AreaStudy.query.filter_by(id=area_id, user_id=user_id).first()
    if not areastudy:
        return jsonify({"message": "Area of study not found or does not belong to the user"}), 422

    # 🔍 Validate if the property exists and belongs to the area of study
    property_to_delete = AreaProperty.query.filter_by(
        id=property_id, area_id=area_id).first()
    if not property_to_delete:
        return jsonify({"message": "property not found or does not belong to the area of study"}), 422

    db.session.delete(property_to_delete)
    db.session.commit()

    return jsonify({"message": "Property deleted successfully"}), 200