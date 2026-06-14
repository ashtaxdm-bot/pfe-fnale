from datetime import datetime
from extensions import db

class CatalogModel(db.Model):
    """Catalogue produit (les modèles de chalets vendus) — source de vérité en base."""
    __tablename__ = "catalog_models"
    id          = db.Column(db.Integer, primary_key=True)
    slug        = db.Column(db.String(60), unique=True, nullable=False)
    name        = db.Column(db.String(150), nullable=False)
    size_m2     = db.Column(db.String(20), nullable=True)
    base_price  = db.Column(db.Integer, nullable=False, default=0)   # en millions DA
    type        = db.Column(db.String(50), nullable=True)
    image       = db.Column(db.String(255), nullable=True)
    description = db.Column(db.Text, nullable=True)
    rooms       = db.Column(db.Integer, default=0)
    bathrooms   = db.Column(db.Integer, default=0)
    rating      = db.Column(db.Float, default=0)
    tags        = db.Column(db.JSON, nullable=True)
    active      = db.Column(db.Boolean, default=True, nullable=False)
    sort_order  = db.Column(db.Integer, default=0)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id, "slug": self.slug, "name": self.name,
            "size_m2": self.size_m2 or "", "base_price": self.base_price or 0,
            "type": self.type or "", "image": self.image or "",
            "description": self.description or "", "rooms": self.rooms or 0,
            "bathrooms": self.bathrooms or 0, "rating": self.rating or 0,
            "tags": self.tags or [], "active": self.active,
            "sort_order": self.sort_order or 0,
        }
