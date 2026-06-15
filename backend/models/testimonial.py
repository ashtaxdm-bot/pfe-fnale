from datetime import datetime
from extensions import db

class Testimonial(db.Model):
    """Avis clients affichés sur la page d'accueil."""
    __tablename__ = "testimonials"
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(120), nullable=False)
    role        = db.Column(db.String(80), nullable=True)
    text        = db.Column(db.Text, nullable=False)
    rating      = db.Column(db.Integer, default=5)
    date        = db.Column(db.String(40), nullable=True)
    active      = db.Column(db.Boolean, default=True, nullable=False)
    sort_order  = db.Column(db.Integer, default=0)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id, "name": self.name, "role": self.role or "Client",
            "text": self.text, "rating": self.rating or 5, "date": self.date or "",
            "active": self.active, "sort_order": self.sort_order or 0,
        }
