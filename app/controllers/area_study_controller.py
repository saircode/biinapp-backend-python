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

    # finding user...
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"message": "user not found"}), 422

    if not name:
        return jsonify({"message": "name is required"}), 400

    # Crear área de estudio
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

    # Construir respuesta con los datos del nuevo registro
    new_area_data = {
        "id": new_area.id,  # Asegúrate de que el modelo tiene un atributo id
        "name": new_area.name,
        "country": new_area.country,
        "state": new_area.state,
        "city": new_area.city,
        "neighborhood": new_area.neighborhood,
    }

    return jsonify({
        "message": "Area of study registered successfully",
        "area_study": new_area_data
    }), 201


def get_area_study(area_id, user_id):
    area_study = AreaStudy.query.get(area_id)
    if not area_study:
        return jsonify({"message": "Area of study not found"}), 404

    if int(area_study.user_id) != int(user_id):
        return jsonify({"message": "Unauthorized access"}), 403

    area_study_data = {
        "id": area_study.id,
        "name": area_study.name,
        "country": area_study.country,
        "state": area_study.state,
        "city": area_study.city,
        "neighborhood": area_study.neighborhood,
    }

    return jsonify({
        "message": "Area of study retrieved successfully",
        "data": area_study_data
    }), 200


def get_all_area_study(user_id):
    areas_of_study = AreaStudy.query.filter_by(user_id=user_id).all()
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
        "message": "Areas of study retrieved successfully",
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

    area_study = AreaStudy.query.get(area_id)
    if not area_study:
        return jsonify({"message": "Area of study not found"}), 404

    if int(area_study.user_id) != int(user_id):
        return jsonify({"message": "Unauthorized access"}), 403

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

    db.session.commit()

    updated_area_data = {
        "id": area_study.id,
        "name": area_study.name,
        "country": area_study.country,
        "state": area_study.state,
        "city": area_study.city,
        "neighborhood": area_study.neighborhood,
    }

    return jsonify({
        "message": "Area of study updated successfully",
        "area_study": updated_area_data
    }), 200
    