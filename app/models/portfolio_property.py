from app import db


class PortfolioProperty(db.Model):
    __tablename__ = 'portfolio_properties'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(250), nullable=False)
    slug = db.Column(db.String(250), nullable=False)

    rental_value = db.Column(db.Integer, nullable=True)
    built_area = db.Column(db.Float, nullable=True)
    address = db.Column(db.String(250), nullable=True)
    latitude = db.Column(db.String(100), nullable=True)
    longitude = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(100), nullable=True)

    # Relación con User
    user = db.relationship('User', back_populates='portfolio_property')
