from app import db


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(250), unique=True, nullable=False)
    name = db.Column(db.String(250), nullable=False)
    password = db.Column(db.String(120), nullable=False)

    # Define the relationship with AreaStudy
    area_study = db.relationship(
        'AreaStudy', back_populates='User', lazy=True)

    area_properties = db.relationship(
        'AreaProperty', back_populates='User', lazy=True)
