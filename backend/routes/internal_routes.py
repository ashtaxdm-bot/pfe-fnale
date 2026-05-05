from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models.internal_message import InternalMessage
from models.user import User
from utils.decorators import role_required

internal_bp = Blueprint("internal", __name__, url_prefix="/api/internal")

@internal_bp.route("/messages", methods=["GET"])
@role_required("admin", "agent")
def get_messages():
    uid = int(get_jwt_identity())
    msgs = InternalMessage.query.filter(
        (InternalMessage.sender_id==uid)|(InternalMessage.receiver_id==uid)
    ).order_by(InternalMessage.created_at.asc()).all()
    return jsonify({"success":True,"messages":[m.to_dict() for m in msgs]}), 200

@internal_bp.route("/messages", methods=["POST"])
@role_required("admin", "agent")
def send_message():
    uid = int(get_jwt_identity())
    d = request.get_json() or {}
    content = str(d.get("content","")).strip()
    receiver_id = d.get("receiver_id")
    if not content or not receiver_id:
        return jsonify({"success":False,"message":"Contenu et destinataire requis."}), 400
    receiver = User.query.get(receiver_id)
    if not receiver or receiver.role not in ["admin","agent"]:
        return jsonify({"success":False,"message":"Destinataire invalide."}), 404
    msg = InternalMessage(sender_id=uid, receiver_id=int(receiver_id), content=content)
    db.session.add(msg); db.session.commit()
    return jsonify({"success":True,"message":msg.to_dict()}), 201

@internal_bp.route("/messages/<int:mid>/read", methods=["PUT"])
@role_required("admin","agent")
def mark_read(mid):
    uid = int(get_jwt_identity())
    msg = InternalMessage.query.get_or_404(mid)
    if msg.receiver_id != uid:
        return jsonify({"success":False,"message":"Non autorisé."}), 403
    msg.is_read = True; db.session.commit()
    return jsonify({"success":True}), 200

@internal_bp.route("/unread-count", methods=["GET"])
@role_required("admin","agent")
def unread_count():
    uid = int(get_jwt_identity())
    count = InternalMessage.query.filter_by(receiver_id=uid, is_read=False).count()
    return jsonify({"success":True,"count":count}), 200

@internal_bp.route("/contacts", methods=["GET"])
@role_required("admin","agent")
def get_contacts():
    """Return list of agents+admins to message"""
    uid = int(get_jwt_identity())
    users = User.query.filter(User.role.in_(["admin","agent"]), User.id!=uid, User.account_status=="approved").all()
    return jsonify({"success":True,"contacts":[u.to_dict() for u in users]}), 200
