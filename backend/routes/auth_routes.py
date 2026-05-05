from datetime import timedelta
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from extensions import db
from models.user import User
from models.quote_request import QuoteRequest
from models.contact_message import ContactMessage
from utils.decorators import role_required
from sqlalchemy import func

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")
def _c(v): return str(v or "").strip()
def _tok(u):
    return create_access_token(identity=str(u.id),
        additional_claims={"role":u.role,"email":u.email,"full_name":u.full_name},
        expires_delta=timedelta(days=7))

@auth_bp.route("/register", methods=["POST"])
def register():
    d = request.get_json() or {}
    name=_c(d.get("full_name")); email=_c(d.get("email")).lower()
    phone=_c(d.get("phone")); pw=_c(d.get("password"))
    role=_c(d.get("account_type") or d.get("role") or "client").lower()
    if not name or not email or not pw:
        return jsonify({"success":False,"message":"Nom, email et mot de passe obligatoires."}), 400
    if len(pw)<6: return jsonify({"success":False,"message":"Mot de passe trop court."}), 400
    if role not in ["client","agent"]: return jsonify({"success":False,"message":"Type invalide."}), 400
    if User.query.filter_by(email=email).first(): return jsonify({"success":False,"message":"Email déjà utilisé."}), 409
    status="pending" if role=="agent" else "approved"
    u=User(full_name=name,email=email,phone=phone,role=role,account_status=status)
    u.set_password(pw); db.session.add(u); db.session.commit()
    return jsonify({"success":True,"message":"Compte créé.","user":u.to_dict()}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    d=request.get_json() or {}
    email=_c(d.get("email")).lower(); pw=_c(d.get("password"))
    u=User.query.filter_by(email=email).first()
    if not u or not u.check_password(pw):
        return jsonify({"success":False,"message":"Email ou mot de passe incorrect."}), 401
    if u.account_status=="pending": return jsonify({"success":False,"message":"Compte agent en attente d'approbation."}), 403
    if u.account_status=="rejected": return jsonify({"success":False,"message":"Demande refusée."}), 403
    return jsonify({"success":True,"message":"Connexion réussie.","access_token":_tok(u),"user":u.to_dict()}), 200

@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    d=request.get_json() or {}
    email=_c(d.get("email")).lower(); new_pw=_c(d.get("new_password"))
    if not email or not new_pw or len(new_pw)<6: return jsonify({"success":False,"message":"Données invalides."}), 400
    u=User.query.filter_by(email=email).first()
    if not u: return jsonify({"success":False,"message":"Aucun compte trouvé."}), 404
    u.set_password(new_pw); db.session.commit()
    return jsonify({"success":True,"message":"Mot de passe mis à jour."}), 200

@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    u=User.query.get(int(get_jwt_identity()))
    if not u: return jsonify({"success":False,"message":"Introuvable."}), 404
    return jsonify({"success":True,"user":u.to_dict()}), 200

@auth_bp.route("/users", methods=["GET"])
@role_required("admin")
def get_users():
    role=_c(request.args.get("role"))
    q=User.query
    if role: q=q.filter_by(role=role)
    return jsonify({"success":True,"users":[u.to_dict() for u in q.order_by(User.created_at.desc()).all()]}), 200

@auth_bp.route("/agents/pending", methods=["GET"])
@role_required("admin")
def pending_agents():
    agents=User.query.filter_by(role="agent",account_status="pending").all()
    return jsonify({"success":True,"agents":[a.to_dict() for a in agents]}), 200

@auth_bp.route("/agents/<int:uid>/approve", methods=["PUT"])
@role_required("admin")
def approve_agent(uid):
    u=User.query.get_or_404(uid); u.account_status="approved"; db.session.commit()
    return jsonify({"success":True,"message":f"Agent {u.full_name} approuvé.","user":u.to_dict()}), 200

@auth_bp.route("/agents/<int:uid>/reject", methods=["PUT"])
@role_required("admin")
def reject_agent(uid):
    u=User.query.get_or_404(uid); u.account_status="rejected"; db.session.commit()
    return jsonify({"success":True,"message":f"Agent {u.full_name} refusé.","user":u.to_dict()}), 200

@auth_bp.route("/dashboard-stats", methods=["GET"])
@role_required("admin")
def dashboard_stats():
    try:
        total_q  = QuoteRequest.query.count()
        nouveau  = QuoteRequest.query.filter_by(status="Nouveau").count()
        contacte = QuoteRequest.query.filter_by(status="Contacte").count()
        attente  = QuoteRequest.query.filter_by(status="En attente").count()
        visite   = QuoteRequest.query.filter_by(status="Visite programmee").count()
        ferme    = QuoteRequest.query.filter_by(status="Ferme").count()
        # Revenue = sum of total_price for all quotes
        revenue_total = db.session.query(func.sum(QuoteRequest.total_price)).scalar() or 0
        revenue_ferme = db.session.query(func.sum(QuoteRequest.total_price)).filter_by(status="Ferme").scalar() or 0
        vd = QuoteRequest.query.filter_by(visite_requested=True,visite_confirmed=False).count()
        contacts_total = ContactMessage.query.count()
        contacts_unread = ContactMessage.query.filter_by(status="non_lu").count()
        return jsonify({
            "success":True,
            "total_users":   User.query.count(),
            "total_clients": User.query.filter_by(role="client").count(),
            "total_agents":  User.query.filter_by(role="agent",account_status="approved").count(),
            "pending_agents":User.query.filter_by(role="agent",account_status="pending").count(),
            "total_quotes":  total_q,
            "new_quotes":    nouveau,
            "visite_demandee": vd,
            "total_contacts":  contacts_total,
            "unread_contacts": contacts_unread,
            "revenue_total":   revenue_total,
            "revenue_ferme":   revenue_ferme,
            "pipeline": {"nouveau":nouveau,"contacte":contacte,"attente":attente,"visite":visite,"ferme":ferme},
        }), 200
    except Exception as e:
        return jsonify({"success":False,"message":str(e)}), 500

@auth_bp.route("/agent-stats", methods=["GET"])
@role_required("admin","agent")
def agent_stats():
    try:
        total  = QuoteRequest.query.count()
        nouveau= QuoteRequest.query.filter_by(status="Nouveau").count()
        cont   = QuoteRequest.query.filter_by(status="Contacte").count()
        att    = QuoteRequest.query.filter_by(status="En attente").count()
        vis    = QuoteRequest.query.filter_by(status="Visite programmee").count()
        fer    = QuoteRequest.query.filter_by(status="Ferme").count()
        vd     = QuoteRequest.query.filter_by(visite_requested=True,visite_confirmed=False).count()
        return jsonify({
            "success":True,
            "quotes":{"total":total,"nouveau":nouveau,"contacte":cont,"en_attente":att,"visite":vis,"ferme":fer,"visite_demandee":vd},
            "contacts":{"total":ContactMessage.query.count(),"non_lu":ContactMessage.query.filter_by(status="non_lu").count()}
        }), 200
    except Exception as e:
        return jsonify({"success":False,"message":str(e)}), 500
