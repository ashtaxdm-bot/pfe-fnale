from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db

class User(db.Model):
    __tablename__ = "users"
    id             = db.Column(db.Integer, primary_key=True)
    full_name      = db.Column(db.String(150), nullable=False)
    email          = db.Column(db.String(150), unique=True, nullable=False)
    phone          = db.Column(db.String(30), nullable=True)
    password_hash  = db.Column(db.String(255), nullable=False)
    role           = db.Column(db.Enum("admin","agent","client", name="user_roles"), nullable=False, default="client")
    account_status = db.Column(db.String(20), nullable=False, default="approved")
    created_at     = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, pw): self.password_hash = generate_password_hash(pw)
    def check_password(self, pw): return check_password_hash(self.password_hash, pw)

    def to_dict(self):
        return {"id":self.id,"full_name":self.full_name,"email":self.email,
                "phone":self.phone or "","role":self.role,"account_status":self.account_status,
                "created_at":self.created_at.isoformat() if self.created_at else None}
