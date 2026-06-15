from datetime import datetime
from extensions import db

class CatalogOption(db.Model):
    """Catalogue des options/équipements du simulateur de devis (avec prix)."""
    __tablename__ = "catalog_options"
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(150), nullable=False)
    price       = db.Column(db.Integer, nullable=False, default=0)   # DA
    category    = db.Column(db.String(80), nullable=True)
    description = db.Column(db.Text, nullable=True)
    image       = db.Column(db.String(255), nullable=True)
    active      = db.Column(db.Boolean, default=True, nullable=False)
    sort_order  = db.Column(db.Integer, default=0)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id, "name": self.name, "price": self.price or 0,
            "category": self.category or "Autres", "description": self.description or "",
            "image": self.image or "", "active": self.active,
            "sort_order": self.sort_order or 0,
        }
