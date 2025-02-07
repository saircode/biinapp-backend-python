from flask import jsonify
from app.models.area_of_study import AreaStudy
from app.models.user import User
from app import db


def register_area_study(data):
    user_id = data.get('user_id')
    name = data.get('name')
    country = data.get('country')
    state = data.get('state')
    city = data.get('city')
    neighborhood = data.get('neighborhood')

    # 🔍 Finding user...
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"message": "user not found"}), 422

    if not name:
        return jsonify({"message": "name is required"}), 400

    # 🏗️ Creating a new area of study
    new_area = AreaStudy(
        user_id=user_id,
        name=name,
        country=country,
        state=state,
        city=city,
        neighborhood=neighborhood
    )
    db.session.add(new_area)
    db.session.commit()

    # 📦 Building response with the new record data
    new_area_data = {
        "id": new_area.id,  # ✅ Ensuring the model has an id attribute
        "name": new_area.name,
        "country": new_area.country,
        "state": new_area.state,
        "city": new_area.city,
        "neighborhood": new_area.neighborhood,
    }

    return jsonify({
        "message": "Area of study registered successfully",  # 🎉 Success message
        "area_study": new_area_data
    }), 201


def get_area_study(area_id, user_id):
    # 🔍 Searching for the area of study
    area_study = AreaStudy.query.get(area_id)
    if not area_study:
        return jsonify({"message": "Area of study not found"}), 404

    # 🚫 Checking user authorization
    if int(area_study.user_id) != int(user_id):
        return jsonify({"message": "Unauthorized access"}), 403

    # 📦 Preparing response data
    area_study_data = {
        "id": area_study.id,
        "name": area_study.name,
        "country": area_study.country,
        "state": area_study.state,
        "city": area_study.city,
        "neighborhood": area_study.neighborhood,
    }

    return jsonify({
        "message": "Area of study retrieved successfully",  # ✅ Success response
        "data": area_study_data
    }), 200


def get_all_area_study(user_id):
    # 📋 Retrieving all areas of study for a user
    areas_of_study = AreaStudy.query.filter_by(
        user_id=user_id).order_by(AreaStudy.id.desc()).all()

    # 🔄 Formatting response data
    areas_of_study_data = [
        {
            "id": area.id,
            "name": area.name,
            "country": area.country,
            "state": area.state,
            "city": area.city,
            "neighborhood": area.neighborhood,
        } for area in areas_of_study
    ]

    return jsonify({
        "message": "Areas of study retrieved successfully",  # ✅ Success message
        "data": areas_of_study_data
    }), 200


def update_area_study(data):
    area_id = data.get('id')
    user_id = data.get('user_id')
    name = data.get('name')
    country = data.get('country')
    state = data.get('state')
    city = data.get('city')
    neighborhood = data.get('neighborhood')

    # 🔍 Finding the area of study
    area_study = AreaStudy.query.get(area_id)
    if not area_study:
        return jsonify({"message": "Area of study not found"}), 404

    # 🚫 Checking user authorization
    if int(area_study.user_id) != int(user_id):
        return jsonify({"message": "Unauthorized access"}), 403

    # ✏️ Updating fields if provided
    if name:
        area_study.name = name
    if country:
        area_study.country = country
    if state:
        area_study.state = state
    if city:
        area_study.city = city
    if neighborhood:
        area_study.neighborhood = neighborhood

    db.session.commit()  # 💾 Saving changes

    # 📦 Preparing updated response data
    updated_area_data = {
        "id": area_study.id,
        "name": area_study.name,
        "country": area_study.country,
        "state": area_study.state,
        "city": area_study.city,
        "neighborhood": area_study.neighborhood,
    }

    return jsonify({
        "message": "Area of study updated successfully",  # ✅ Success response
        "area_study": updated_area_data
    }), 200


def delete_area_study(area_id, user_id):
    # 🔍 Searching for the area of study
    area_study = AreaStudy.query.get(area_id)
    if not area_study:
        return jsonify({"message": "Area of study not found"}), 404

    # 🚫 Checking user authorization
    if int(area_study.user_id) != int(user_id):
        return jsonify({"message": "Unauthorized access"}), 403

    db.session.delete(area_study)  # 🗑️ Deleting the area of study
    db.session.commit()

    return jsonify({
        "message": "Area of study deleted successfully"  # ✅ Success message
    }), 200
