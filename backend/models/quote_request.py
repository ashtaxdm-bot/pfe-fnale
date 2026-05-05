from datetime import datetime
from extensions import db

class QuoteRequest(db.Model):
    __tablename__ = "quote_requests"
    id              = db.Column(db.Integer, primary_key=True)
    client_name     = db.Column(db.String(150), nullable=False)
    phone           = db.Column(db.String(30), nullable=False, default="")
    email           = db.Column(db.String(150), nullable=False)
    wilaya          = db.Column(db.String(100), nullable=False, default="")
    chalet_type     = db.Column(db.String(50), nullable=False, default="mobile")
    model           = db.Column(db.String(150), nullable=True)
    surface         = db.Column(db.Float, nullable=True)
    usage_type      = db.Column(db.String(100), nullable=True)
    priority        = db.Column(db.String(100), nullable=True)
    options         = db.Column(db.JSON, nullable=True)
    total_price     = db.Column(db.Float, nullable=False, default=0)
    # Status étendu
    status          = db.Column(db.String(50), default="Nouveau", nullable=False)
    message         = db.Column(db.Text, nullable=True)
    agent_note      = db.Column(db.Text, nullable=True)
    # Visite
    visite_requested  = db.Column(db.Boolean, default=False)
    visite_date       = db.Column(db.String(20), nullable=True)
    visite_heure      = db.Column(db.String(10), nullable=True)
    visite_confirmed  = db.Column(db.Boolean, default=False)
    # Suivi construction & livraison
    delai_fabrication = db.Column(db.Integer, nullable=True)   # semaines
    date_debut_construction = db.Column(db.String(20), nullable=True)
    date_livraison_prevue   = db.Column(db.String(20), nullable=True)
    date_livraison_reelle   = db.Column(db.String(20), nullable=True)
    construction_progress   = db.Column(db.Integer, default=0)   # 0-100 %
    construction_note       = db.Column(db.Text, nullable=True)
    # Facture & Paiement
    facture_finale    = db.Column(db.Float, nullable=True)    # montant facture final
    facture_note      = db.Column(db.Text, nullable=True)     # détails facture
    facture_validee   = db.Column(db.Boolean, default=False)
    montant_verse     = db.Column(db.Float, default=0)        # total versé
    versements        = db.Column(db.JSON, nullable=True)     # [{date, montant, note}]
    paiement_complet  = db.Column(db.Boolean, default=False)
    # Assignation
    assigned_agent_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at      = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at      = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    assigned_agent  = db.relationship("User", backref="assigned_quotes", foreign_keys=[assigned_agent_id])

    def to_dict(self):
        montant_final = self.facture_finale or self.total_price or 0
        verse = self.montant_verse or 0
        solde = montant_final - verse
        return {
            "id":self.id,"client_name":self.client_name,"phone":self.phone or "",
            "email":self.email,"wilaya":self.wilaya or "","chalet_type":self.chalet_type,
            "model":self.model or "","surface":self.surface,"usage_type":self.usage_type or "",
            "priority":self.priority or "","options":self.options or [],
            "total_price":self.total_price or 0,"status":self.status,
            "message":self.message or "","agent_note":self.agent_note or "",
            "visite_requested":self.visite_requested or False,
            "visite_date":self.visite_date or "","visite_heure":self.visite_heure or "",
            "visite_confirmed":self.visite_confirmed or False,
            # Construction
            "delai_fabrication":self.delai_fabrication,
            "date_debut_construction":self.date_debut_construction or "",
            "date_livraison_prevue":self.date_livraison_prevue or "",
            "date_livraison_reelle":self.date_livraison_reelle or "",
            "construction_progress":self.construction_progress or 0,
            "construction_note":self.construction_note or "",
            # Paiement
            "facture_finale":self.facture_finale,
            "facture_note":self.facture_note or "",
            "facture_validee":self.facture_validee or False,
            "montant_verse":verse,
            "versements":self.versements or [],
            "paiement_complet":self.paiement_complet or False,
            "solde_restant":max(0, solde),
            "montant_final":montant_final,
            # Agent
            "assigned_agent_id":self.assigned_agent_id,
            "created_at":self.created_at.isoformat() if self.created_at else None,
            "updated_at":self.updated_at.isoformat() if self.updated_at else None,
        }
