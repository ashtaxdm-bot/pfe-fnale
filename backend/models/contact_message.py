from datetime import datetime
from extensions import db

class ContactMessage(db.Model):
    __tablename__ = "contact_messages"
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(150), nullable=False)
    email       = db.Column(db.String(150), nullable=False)
    phone       = db.Column(db.String(30), nullable=True)
    message     = db.Column(db.Text, nullable=False)
    wilaya      = db.Column(db.String(100), nullable=True)
    status      = db.Column(db.String(30), nullable=False, default="non_lu")
    agent_reply = db.Column(db.Text, nullable=True)
    # Présent dans le schéma MySQL (FK -> users.id) : aligné ici pour que l'ORM
    # corresponde à la table (la base est la source de vérité).
    assigned_agent_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {"id":self.id,"name":self.name,"email":self.email,"phone":self.phone or "",
                "message":self.message,"wilaya":self.wilaya or "","status":self.status,
                "agent_reply":self.agent_reply or "",
                "assigned_agent_id":self.assigned_agent_id,
                "created_at":self.created_at.isoformat() if self.created_at else None}
