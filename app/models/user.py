from app import db


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(250), unique=True, nullable=False)
    name = db.Column(db.String(250), nullable=False)
    password = db.Column(db.String(120), nullable=False)

    # Define the relationship with AreaStudy
    area_study = db.relationship(
        'AreaStudy', back_populates='user', lazy=True)

    # Define the relationship with AreaProperty (corrected)
    area_property = db.relationship(
        'AreaProperty', back_populates='user', lazy=True)

    # Define the relationship with PortfolioProperty
    portfolio_property = db.relationship(
        'PortfolioProperty', back_populates='user', lazy=True)
