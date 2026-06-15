from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from extensions import db
from models.internal_message import InternalMessage
from models.user import User

internal_bp = Blueprint("internal", __name__, url_prefix="/api/internal")

def _uid():  return int(get_jwt_identity())
def _role(): return get_jwt().get("role")

@internal_bp.route("/messages", methods=["GET"])
@jwt_required()
def get_messages():
    """Toutes les conversations de l'utilisateur courant (envoyées + reçues)."""
    uid = _uid()
    msgs = InternalMessage.query.filter(
        (InternalMessage.sender_id == uid) | (InternalMessage.receiver_id == uid)
    ).order_by(InternalMessage.created_at.asc()).all()
    return jsonify({"success": True, "messages": [m.to_dict() for m in msgs]}), 200

@internal_bp.route("/messages", methods=["POST"])
@jwt_required()
def send_message():
    uid = _uid(); role = _role()
    d = request.get_json() or {}
    content = str(d.get("content", "")).strip()
    receiver_id = d.get("receiver_id")
    if not content or not receiver_id:
        return jsonify({"success": False, "message": "Contenu et destinataire requis."}), 400
    receiver = User.query.get(receiver_id)
    if not receiver:
        return jsonify({"success": False, "message": "Destinataire invalide."}), 404
    # Un client ne peut écrire qu'au staff ; le staff peut écrire à tout le monde.
    if role == "client" and receiver.role not in ("admin", "agent"):
        return jsonify({"success": False, "message": "Destinataire invalide."}), 403
    msg = InternalMessage(sender_id=uid, receiver_id=int(receiver_id), content=content)
    db.session.add(msg); db.session.commit()
    return jsonify({"success": True, "message": msg.to_dict()}), 201

@internal_bp.route("/messages/<int:mid>/read", methods=["PUT"])
@jwt_required()
def mark_read(mid):
    uid = _uid()
    msg = InternalMessage.query.get_or_404(mid)
    if msg.receiver_id != uid:
        return jsonify({"success": False, "message": "Non autorisé."}), 403
    msg.is_read = True; db.session.commit()
    return jsonify({"success": True}), 200

@internal_bp.route("/unread-count", methods=["GET"])
@jwt_required()
def unread_count():
    uid = _uid()
    count = InternalMessage.query.filter_by(receiver_id=uid, is_read=False).count()
    return jsonify({"success": True, "count": count}), 200

@internal_bp.route("/contacts", methods=["GET"])
@jwt_required()
def get_contacts():
    """Interlocuteurs possibles :
       - client  → le staff (admins + agents approuvés)
       - staff   → tout le monde sauf soi (staff + clients)"""
    uid = _uid(); role = _role()
    if role == "client":
        users = User.query.filter(
            User.role.in_(["admin", "agent"]),
            User.id != uid,
            User.account_status == "approved",
        ).order_by(User.role.asc(), User.full_name.asc()).all()
    else:
        users = User.query.filter(User.id != uid)\
            .order_by(User.role.asc(), User.full_name.asc()).all()
    return jsonify({"success": True, "contacts": [u.to_dict() for u in users]}), 200
