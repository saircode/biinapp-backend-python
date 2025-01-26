from app import db

class AreaStudy(db.Model):
    __tablename__ = 'areas_study'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(250), nullable=False)    # nombre personalizado para el area
    country = db.Column(db.String(250), nullable=True)     # pais
    state = db.Column(db.String(250), nullable=True)    # estado / departatamento
    city = db.Column(db.String(250), nullable=True)            # municipio
    neighborhood = db.Column(db.String(250), nullable=True)  # colonia
