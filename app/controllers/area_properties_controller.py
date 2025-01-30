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

    # 🔍 Finding user...
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"message": "user not found"}), 422

    areastudy = AreaStudy.query.filter_by(id=area_id).first()
    if not areastudy:
        return jsonify({"message": "area of study not found"}), 422

    if not name:
        return jsonify({"message": "name is required"}), 400

    # 🏗️ Creating a new property to area selected
    new_property = AreaProperty(
        user_id=user_id,
        area_id=area_id,
        name=name,
        rental_value=rental_value,
        built_area=built_area,
        property_to_buy=property_to_buy,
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
    }

    return jsonify({
        "message": "Property registered successfully",  # 🎉 Success message
        "property": new_property_data
    }), 201
