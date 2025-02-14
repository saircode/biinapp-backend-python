from app import db


class AreaProperty(db.Model):
    __tablename__ = 'area_properties'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    area_id = db.Column(db.Integer, db.ForeignKey(
        'areas_study.id', ondelete="CASCADE"), nullable=False)
    name = db.Column(db.String(250), nullable=False)
    rental_value = db.Column(db.Integer, nullable=True)
    built_area = db.Column(db.Float, nullable=True)
    property_to_buy = db.Column(db.Boolean, nullable=True, default=False)
    address = db.Column(db.String(250), nullable=True)
    latitude = db.Column(db.String(100), nullable=True)
    longitude = db.Column(db.String(100), nullable=True)
    closing_costs = db.Column(db.Integer, nullable=True)
    repair_costs = db.Column(db.Integer, nullable=True)
    other_costs = db.Column(db.Integer, nullable=True)

    # Relación con User
    user = db.relationship('User', back_populates='area_property')

    # Relación con AreaStudy
    area_study = db.relationship('AreaStudy', back_populates='area_property')
