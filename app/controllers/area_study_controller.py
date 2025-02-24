from flask import jsonify
from app.models.area_of_study import AreaStudy
from app.models.area_property import AreaProperty
from app.models.user import User
from app import db


def register_area_study(data):
    user_id = data.get('user_id')
    name = data.get('name')
    country = data.get('country')
    state = data.get('state')
    city = data.get('city')
    neighborhood = data.get('neighborhood')

    # 🔍 Validate user existence
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"message": "User not found"}), 422

    if not name:
        return jsonify({"message": "Name is required"}), 400

    # 🔢 Count existing areas of study for the user
    area_count = AreaStudy.query.filter_by(user_id=user_id).count()

    # 🖼️ Assign image value (max 20)
    image_number = min(area_count + 1, 20)
    image_filename = f"{image_number}.jpg"

    # 🏗️ Create a new area of study
    new_area = AreaStudy(
        user_id=user_id,
        name=name,
        country=country,
        state=state,
        city=city,
        neighborhood=neighborhood,
        image=image_filename  # Assign the generated image name
    )

    db.session.add(new_area)
    db.session.commit()

    # 📦 Build response
    new_area_data = {
        "id": new_area.id,
        "name": new_area.name,
        "country": new_area.country,
        "state": new_area.state,
        "city": new_area.city,
        "neighborhood": new_area.neighborhood,
        "image": new_area.image
    }

    return jsonify({
        "message": "Area of study registered successfully",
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

    # 🔍 Fetching related properties
    properties = AreaProperty.query.filter_by(area_id=area_id).all()

    properties_data = [
        {
            "id": prop.id,
            "name": prop.name,
            "rental_value": prop.rental_value,
            "built_area": prop.built_area,
            "property_to_buy": prop.property_to_buy,
            "address": prop.address,
            "latitude": prop.latitude,
            "longitude": prop.longitude,
            "PAM2": prop.rental_value / prop.built_area if prop.built_area and not prop.property_to_buy else None,
            "closing_costs": prop.closing_costs,
            "repair_costs": prop.repair_costs,
            "other_costs": prop.other_costs
        } for prop in properties
    ]

    # 📦 Preparing response data
    area_study_data = {
        "id": area_study.id,
        "name": area_study.name,
        "country": area_study.country,
        "state": area_study.state,
        "city": area_study.city,
        "neighborhood": area_study.neighborhood,
        "image": area_study.image,
        "properties": properties_data,
        "sumTotalPAM2": sum([prop.rental_value / prop.built_area for prop in properties if prop.built_area and not prop.property_to_buy]),
        "PPAM2": sum([prop.rental_value / prop.built_area for prop in properties if prop.built_area and not prop.property_to_buy]) / len([prop for prop in properties if prop.built_area and not prop.property_to_buy]) if len([prop for prop in properties if prop.built_area and not prop.property_to_buy]) else None
    }

    # Check if any property has property_to_buy set to True
    if any(prop.property_to_buy for prop in properties):
        area_study_data["idPropertyToBuy"] = next(
            (prop.id for prop in properties if prop.property_to_buy), None)
        #

        # Find the property with property_to_buy set to True
        property_to_buy = next(
            (prop for prop in properties if prop.property_to_buy), None)

        # Calculate PEA
        if property_to_buy:
            area_study_data["PEA"] = area_study_data["PPAM2"] * \
                property_to_buy.built_area
        else:
            area_study_data["PEA"] = 0

        # Calculate PBN
        ORP = 0.6
        area_study_data["PBN"] = (area_study_data["PEA"] * 100) / ORP

        # calculate PMN
        area_study_data["PMN"] = area_study_data["PBN"] - property_to_buy.closing_costs - \
            property_to_buy.repair_costs - property_to_buy.other_costs

        # calculate POI
        area_study_data["POI"] = area_study_data["PMN"] - \
            area_study_data["PMN"] * 0.15

    return jsonify({
        "message": "Area of study retrieved successfully",  # ✅ Success response
        "data": area_study_data
    }), 200


def get_all_area_study(user_id):
    # 📋 Retrieving all areas of study for a user
    areas_of_study = AreaStudy.query.filter_by(
        user_id=user_id).order_by(AreaStudy.id.desc()).all()

    # 🔄 Formatting response data
    areas_of_study_data = []
    for area in areas_of_study:
        """Solo se calcula el PAM2 y el PPAM2 sin la propiedad para comprar ya que ese dato se usa para calcular el PEA, PBN, PMN y POI"""
        properties = AreaProperty.query.filter_by(
            area_id=area.id).all()
        sum_total_pam2 = sum(
            [prop.rental_value / prop.built_area for prop in properties if prop.built_area and not prop.property_to_buy])
        ppam2 = sum_total_pam2 / len([prop for prop in properties if prop.built_area and not prop.property_to_buy]) if len(
            [prop for prop in properties if prop.built_area and not prop.property_to_buy]) else None
        # Find the property with property_to_buy set to True
        property_to_buy = next(
            (prop for prop in properties if prop.property_to_buy), None)

        if property_to_buy:
            # Calculate PEA
            pea = ppam2 * property_to_buy.built_area

            # Calculate PBN
            ORP = 0.6
            pbn = (pea * 100) / ORP

            # calculate PMN
            pmn = pbn - property_to_buy.closing_costs - \
                property_to_buy.repair_costs - property_to_buy.other_costs

            # calculate POI
            poi = pmn - (pmn * 0.15)
        else:
            pea = 0
            pbn = 0
            pmn = 0
            poi = 0

        areas_of_study_data.append({
            "id": area.id,
            "name": area.name,
            "country": area.country,
            "state": area.state,
            "city": area.city,
            "neighborhood": area.neighborhood,
            "image": area.image,
            "sumTotalPAM2": sum_total_pam2,
            "PPAM2": ppam2,
            "PEA": pea,
            "PBN": pbn,
            "totalProperties": len(properties),
            "PMN": pmn,
            "POI": poi
        })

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
