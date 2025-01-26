from flask import jsonify
from app.models.area_of_study import AreaStudy
from app import db


def register_area_study(data):
    name = data.get('name')
    country = data.get('country')
    state = data.get('state')
    city = data.get('city')
    neighborhood = data.get('neighborhood')

    if not name:
        return jsonify({"message": "name is required"}), 400

    # Crear área de estudio
    new_area = AreaStudy(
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
