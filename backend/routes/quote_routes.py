from datetime import datetime
from flask import Blueprint, request, jsonify
from extensions import db
from models.quote_request import QuoteRequest
from utils.decorators import role_required

quote_bp = Blueprint("quotes", __name__, url_prefix="/api/quotes")
def _c(v): return str(v or "").strip()

@quote_bp.route("/submit", methods=["POST"])
@quote_bp.route("", methods=["POST"])
def create_quote():
    d=request.get_json() or {}
    client_name=_c(d.get("client_name") or d.get("full_name"))
    phone=_c(d.get("phone")); email=_c(d.get("email")).lower()
    wilaya=_c(d.get("wilaya")); chalet_type=_c(d.get("chalet_type") or "mobile")
    model=_c(d.get("model") or d.get("project_type"))
    options=d.get("options") or []
    if not isinstance(options,list): options=[]
    try:
        surface_val=float(d.get("surface")) if d.get("surface") not in [None,""] else None
        total_val=float(d.get("total_price") or 0)
    except: surface_val=None; total_val=0
    if not client_name or not email:
        return jsonify({"success":False,"message":"Nom et email obligatoires."}), 400
    q=QuoteRequest(client_name=client_name,phone=phone,email=email,wilaya=wilaya,
        chalet_type=chalet_type,model=model or None,surface=surface_val,
        usage_type=_c(d.get("usage_type")) or None,priority=_c(d.get("priority")) or None,
        options=options,total_price=total_val,message=_c(d.get("message")) or None,status="Nouveau")
    # Demande de visite formulée dès la soumission (ex. via le chatbot) →
    # la rendre visible côté agent dans « Visites demandées ».
    if d.get("visite_requested") in (True,"true","True",1,"1","oui","Oui","OUI","yes"):
        q.visite_requested=True
        vd=_c(d.get("visite_date")); vh=_c(d.get("visite_heure"))
        if vd: q.visite_date=vd
        if vh: q.visite_heure=vh
    db.session.add(q); db.session.commit()
    return jsonify({"success":True,"message":"Demande enregistrée.","quote":q.to_dict()}), 201

@quote_bp.route("/<int:qid>/update", methods=["PUT"])
def update_quote(qid):
    """Édition d'un devis existant (client/agent). Met à jour les champs modifiables.
    Posture d'auth identique à /submit (ouverte) — voir AUDIT_REPORT.md C5 (IDOR)."""
    q=QuoteRequest.query.get_or_404(qid)
    d=request.get_json() or {}
    if d.get("client_name") or d.get("full_name"):
        q.client_name=_c(d.get("client_name") or d.get("full_name"))
    if d.get("email"): q.email=_c(d.get("email")).lower()
    if "phone" in d: q.phone=_c(d.get("phone"))
    if "wilaya" in d: q.wilaya=_c(d.get("wilaya"))
    if d.get("chalet_type"): q.chalet_type=_c(d.get("chalet_type"))
    if ("model" in d) or ("project_type" in d):
        q.model=_c(d.get("model") or d.get("project_type")) or None
    if "usage_type" in d: q.usage_type=_c(d.get("usage_type")) or None
    if "priority" in d: q.priority=_c(d.get("priority")) or None
    if "message" in d: q.message=_c(d.get("message")) or None
    if "options" in d:
        opts=d.get("options") or []
        q.options=opts if isinstance(opts,list) else []
    if d.get("surface") not in [None,""]:
        try: q.surface=float(d.get("surface"))
        except: pass
    if d.get("total_price") not in [None,""]:
        try: q.total_price=float(d.get("total_price"))
        except: pass
    db.session.commit()
    return jsonify({"success":True,"message":"Devis mis à jour.","quote":q.to_dict()}), 200

@quote_bp.route("", methods=["GET"])
@role_required("admin","agent")
def get_quotes():
    try:
        status=_c(request.args.get("status")); wilaya=_c(request.args.get("wilaya"))
        q=QuoteRequest.query
        if status: q=q.filter_by(status=status)
        if wilaya: q=q.filter_by(wilaya=wilaya)
        return jsonify({"success":True,"quotes":[x.to_dict() for x in q.order_by(QuoteRequest.created_at.desc()).all()]}), 200
    except Exception as e:
        return jsonify({"success":False,"message":str(e)}), 500

@quote_bp.route("/<int:qid>", methods=["GET"])
@role_required("admin","agent")
def get_quote(qid):
    q=QuoteRequest.query.get_or_404(qid)
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/status", methods=["PUT"])
@role_required("admin","agent")
def update_status(qid):
    q=QuoteRequest.query.get_or_404(qid)
    data=request.get_json() or {}; status=_c(data.get("status"))
    allowed=["Nouveau","Contacte","En attente","Visite programmee","En construction","Livre","Ferme","Paye","Annule"]
    if status not in allowed: return jsonify({"success":False,"message":"Statut invalide."}), 400
    q.status=status; db.session.commit()
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/note", methods=["PUT"])
@role_required("admin","agent")
def update_note(qid):
    q=QuoteRequest.query.get_or_404(qid); data=request.get_json() or {}
    q.agent_note=_c(data.get("agent_note")) or None; db.session.commit()
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/demander-visite", methods=["PUT"])
def demander_visite(qid):
    q=QuoteRequest.query.get_or_404(qid); data=request.get_json() or {}
    try:
        q.visite_requested=True; q.visite_date=_c(data.get("visite_date"))
        q.visite_heure=_c(data.get("visite_heure")); q.status="En attente"; db.session.commit()
    except:
        db.session.rollback(); q.status="En attente"; db.session.commit()
    return jsonify({"success":True,"message":"Demande de visite envoyée.","quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/confirmer-visite", methods=["PUT"])
@role_required("admin","agent")
def confirmer_visite(qid):
    q=QuoteRequest.query.get_or_404(qid); data=request.get_json() or {}
    try:
        q.visite_confirmed=True; q.status="Visite programmee"
        if data.get("visite_date"): q.visite_date=_c(data.get("visite_date"))
        if data.get("visite_heure"): q.visite_heure=_c(data.get("visite_heure"))
        if data.get("agent_note"): q.agent_note=_c(data.get("agent_note"))
        db.session.commit()
    except:
        db.session.rollback(); q.status="Visite programmee"; db.session.commit()
    return jsonify({"success":True,"message":"Visite confirmée.","quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/construction", methods=["PUT"])
@role_required("admin","agent")
def update_construction(qid):
    """Mettre à jour le suivi de construction"""
    q=QuoteRequest.query.get_or_404(qid); data=request.get_json() or {}
    if data.get("delai_fabrication") is not None:
        try: q.delai_fabrication=int(data["delai_fabrication"])
        except: pass
    if data.get("date_debut_construction"): q.date_debut_construction=_c(data["date_debut_construction"])
    if data.get("date_livraison_prevue"): q.date_livraison_prevue=_c(data["date_livraison_prevue"])
    if data.get("date_livraison_reelle"): q.date_livraison_reelle=_c(data["date_livraison_reelle"])
    if data.get("construction_progress") is not None:
        try: q.construction_progress=max(0,min(100,int(data["construction_progress"])))
        except: pass
    if data.get("construction_note") is not None: q.construction_note=_c(data["construction_note"])
    if data.get("status"): q.status=_c(data["status"])
    db.session.commit()
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/facture", methods=["PUT"])
@role_required("admin","agent")
def update_facture(qid):
    """Modifier la facture finale"""
    q=QuoteRequest.query.get_or_404(qid); data=request.get_json() or {}
    if data.get("facture_finale") is not None:
        try: q.facture_finale=float(data["facture_finale"])
        except: pass
    if data.get("facture_note") is not None: q.facture_note=_c(data["facture_note"])
    if data.get("facture_validee") is not None: q.facture_validee=bool(data["facture_validee"])
    db.session.commit()
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/versement", methods=["POST"])
@role_required("admin","agent")
def add_versement(qid):
    """Enregistrer un versement du client"""
    q=QuoteRequest.query.get_or_404(qid); data=request.get_json() or {}
    try: montant=float(data.get("montant",0))
    except: return jsonify({"success":False,"message":"Montant invalide."}), 400
    if montant<=0: return jsonify({"success":False,"message":"Montant doit être positif."}), 400
    note=_c(data.get("note",""))
    date_v=_c(data.get("date") or datetime.utcnow().strftime("%Y-%m-%d"))
    versements=q.versements or []
    versements.append({"date":date_v,"montant":montant,"note":note,"created_at":datetime.utcnow().isoformat()})
    q.versements=versements
    q.montant_verse=(q.montant_verse or 0)+montant
    montant_final=q.facture_finale or q.total_price or 0
    if q.montant_verse>=montant_final:
        q.paiement_complet=True
        if q.status not in ["Livre"]: q.status="Paye"
    db.session.commit()
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/versement/<int:vidx>", methods=["DELETE"])
@role_required("admin","agent")
def delete_versement(qid, vidx):
    """Supprimer un versement"""
    q=QuoteRequest.query.get_or_404(qid)
    versements=q.versements or []
    if vidx>=len(versements): return jsonify({"success":False,"message":"Versement introuvable."}), 404
    montant=versements[vidx].get("montant",0)
    versements.pop(vidx)
    q.versements=versements
    q.montant_verse=max(0,(q.montant_verse or 0)-montant)
    q.paiement_complet=(q.montant_verse>=(q.facture_finale or q.total_price or 1))
    db.session.commit()
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>/assign", methods=["PUT"])
@role_required("admin")
def assign_agent(qid):
    q=QuoteRequest.query.get_or_404(qid); data=request.get_json() or {}
    q.assigned_agent_id=data.get("agent_id"); db.session.commit()
    return jsonify({"success":True,"quote":q.to_dict()}), 200

@quote_bp.route("/<int:qid>", methods=["DELETE"])
@role_required("admin")
def delete_quote(qid):
    q=QuoteRequest.query.get_or_404(qid); db.session.delete(q); db.session.commit()
    return jsonify({"success":True}), 200

# ── Client message on quote (client → agent) ──
@quote_bp.route("/client-message", methods=["POST"])
def client_message():
    """Client envoie un message lié à son devis (par email)"""
    d=request.get_json() or {}
    email=_c(d.get("email")).lower(); msg=_c(d.get("message"))
    if not email or not msg: return jsonify({"success":False,"message":"Email et message requis."}), 400
    quotes=QuoteRequest.query.filter_by(email=email).order_by(QuoteRequest.created_at.desc()).all()
    if not quotes: return jsonify({"success":False,"message":"Aucun devis trouvé pour cet email."}), 404
    q=quotes[0]
    msgs=q.versements or []  # reuse JSON field — no, use construction_note
    # Append to agent_note as message log
    prev=q.agent_note or ""
    ts = datetime.utcnow().strftime('%d/%m/%Y %H:%M')
    q.agent_note=(prev + "\n\n[MSG CLIENT " + ts + "]\n" + msg).strip()
    db.session.commit()
    return jsonify({"success":True,"message":"Message envoyé à l'agent.","quote_id":q.id}), 200
