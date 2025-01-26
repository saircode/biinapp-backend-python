from flask import Blueprint, request
from app.controllers.area_study_controller import register_area_study
from flask_jwt_extended import jwt_required

area_study = Blueprint('area_study', __name__, url_prefix='/v1')


@area_study.route('/area-study', methods=['POST'])
@jwt_required()
def can_register():
    data = request.json
    return register_area_study(data)
