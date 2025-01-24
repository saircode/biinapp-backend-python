from flask import Flask, jsonify, request
app = Flask(__name__)

areasOfStudy = []


@app.route("/market-research-area/", methods=["GET", "POST", "PUT"])
def requestMRA():
    if request.method == "GET":
        # Obtener el parámetro de consulta 'name' de la URL
        name = request.args.get("name")

        # Si no se envía 'name' o está vacío, devolver todos los registros
        if not name:
            return jsonify(areasOfStudy), 200

        # Buscar el area con el nombre especificado
        area = next(
            (area for area in areasOfStudy if area["name"].lower() == name.lower()), None)

        # Si no se encuentra el area, devolver un mensaje de error
        if area is None:
            return jsonify({"error": "Area not found"}), 404

        # Devolver los datos del area encontrado
        return jsonify(area), 200

    elif request.method == "PUT":
        data = request.get_json()

        # Obtener el nombre del area a actualizar
        name = data.get("name")
        if not name:
            return jsonify({"error": "Name is required to update a area"}), 400

        # Encontrar el area por nombre
        area = next(
            (area for area in areasOfStudy if area["name"].lower() == name.lower()), None)
        if area is None:
            return jsonify({"error": "area not found"}), 404

        # Actualizar los campos existentes con los nuevos datos si están presentes
        for key in ["name", "city", "neightborhood"]:
            if key in data:
                area[key] = data[key]

        return jsonify(area), 200

    elif request.method == "POST":
        data = request.get_json()
        errors = []

        # Obtener los campos necesarios
        city = data.get("city")
        name = data.get("name")
        neightborhood = data.get("neightborhood")

        if not name:
            errors.append("Name is required")
        if not city:
            errors.append("city is required")

        if len(errors) > 0:  # Cambiado para verificar si hay errores
            return jsonify({"errors": errors}), 400

        # Encontrar el area por nombre para validar si ya existe
        area = next(
            (area for area in areasOfStudy if area["name"].lower() == name.lower()), None)
        if area:
            return jsonify({"error": "area already exists"}), 400

        # Si el area no existe, agregar el nuevo area
        newarea = {
            "name": name,
            "city": city,
            "name": name,
            "neightborhood": neightborhood,
            # Agregar otros campos necesarios como name, neightborhood, lifespan, etc.
        }
        areasOfStudy.append(newarea)  # Cambiado para usar append

        # Cambiado para retornar el nuevo area y el código de estado 201
        return jsonify(newarea), 201


"""Run server for debug app"""
if __name__ == "__main__":
    app.run(debug=True)
