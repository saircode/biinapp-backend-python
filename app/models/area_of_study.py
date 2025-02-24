from app import db

class AreaStudy(db.Model):
    __tablename__ = 'areas_study'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(250), nullable=False)
    country = db.Column(db.String(250), nullable=True)
    state = db.Column(db.String(250), nullable=True)
    city = db.Column(db.String(250), nullable=True)
    neighborhood = db.Column(db.String(250), nullable=True)
    image = db.Column(db.String(250), nullable=True)

    # Relación con User
    user = db.relationship('User', back_populates='area_study')

    # Relación con AreaProperty con eliminación en cascada
    area_property = db.relationship(
        'AreaProperty',
        back_populates='area_study',
        cascade="all, delete-orphan",
        passive_deletes=True
    )